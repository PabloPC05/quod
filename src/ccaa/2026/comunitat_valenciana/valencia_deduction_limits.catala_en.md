> Module Valencia_deduction_limits
> Using Fiscal_types

# W2-CV-03 — Límites de base liquidable y minoración proporcional de las deducciones (art. 4.Cuatro, Cinco y art. 7)

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(Ley 13/1997, de 23 de diciembre, del tramo autonómico del Impuesto sobre la Renta de las Personas
Físicas y restantes tributos cedidos de la Comunitat Valenciana; `BOE-A-1998-8202`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`, fijado en `sources/MANIFEST.json`). Es la redacción
vigente en el ejercicio 2026: el cuerpo del fichero incorpora el art. 18 de la Ley 5/2026, de 31 de
julio, con efectos 1 de enero de 2026. La redacción con efectos 1 de enero de 2027 que el mismo
fichero lleva en una nota «Téngase en cuenta» no se transcribe ni se usa (`sources/README.md`,
«Comunitat Valenciana»: las dos redacciones entraron en el mismo commit y no hay instantánea
`pre2027` posible; `AGENTS.md` §5.10). Las notas `<small>` de consolidación del BOE se omiten
porque no forman parte del texto articulado.

El *scope* del módulo, `ValenciaDeductionsIncomeLimits`, es la `catala-metadata` congelada por el
Planner (`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-03`; artículos Valencia
4.Cuatro, Valencia 4.Cinco y Valencia 7; huella
`acb3883e2f9b2580a21ed07a638a02000186280cf798696b56849e8e25f0454c`) y se reproduce aquí sin
cambios.

El módulo no calcula ninguna deducción: publica tres límites de renta y tres coeficientes de
minoración. Cada deducción del apartado uno del art. 4 recibe el par que le corresponde como dato
del llamador y aplica el coeficiente al **límite** de deducción, no al resultado (ADR 005 §12).

## Artículo 4, apartado Cuatro — dos escalones de base liquidable

Cuatro. A los efectos de lo dispuesto en los subapartados 1 y 2 del párrafo primero de la letra a), en el párrafo primero de la letra b), en el párrafo primero de la letra c), en el párrafo primero de la letra d), cuando el contribuyente pertenezca a una familia numerosa o monoparental de categoría general; en el punto 2 del párrafo segundo de la letra e), en el punto 3 del párrafo segundo de la letra f), en el párrafo primero de la letra g), en el párrafo primero de la letra h), en el párrafo sexto de la letra i), en el segundo párrafo de las letras k) y l), en el punto 4.º del párrafo segundo de la letra n), en el punto 3.º del párrafo segundo de la letra ñ), el cuarto párrafo de la letra u, en el punto 3 del párrafo segundo de la letra v), en el párrafo segundo de la letra w), en el párrafo primero de la letra y) y en el párrafo segundo de la letra Ab del apartado uno del artículo cuarto de esta ley la suma de la base liquidable general y de la base liquidable del ahorro no podrá ser superior a los 30.000 euros, en tributación individual, o a 47.000 euros, en tributación conjunta.

A los efectos de lo dispuesto en el párrafo primero de la letra d del apartado uno del artículo cuarto de esta ley, cuando el contribuyente pertenezca a una familia numerosa o monoparental de categoría especial, la suma de la base liquidable general y de la base liquidable del ahorro no podrá ser superior a 35.000 euros, en tributación individual, o a 58.000 euros, en tributación conjunta.

## Artículo 4, apartado Cinco — suelo, techo y minoración proporcional

Cinco. 1. En los supuestos a los que se refiere el párrafo primero del apartado cuatro de este artículo, los importes y límites de deducción se aplicarán a los contribuyentes cuya suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 27.000 euros, en tributación individual, o inferior a 44.000 euros, en tributación conjunta.

Cuando la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente esté comprendida entre 27.000 y 30.000 euros, en tributación individual, o entre 44.000 y 47.000 euros, en tributación conjunta, los importes y límites de deducción serán los siguientes:

a) En tributación individual, el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 3.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 27.000).

b) En tributación conjunta, el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 3.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 44.000).

2\. En el supuesto al que se refiere el párrafo segundo del apartado cuatro de este artículo, el importe de deducción se aplicará a los contribuyentes cuya suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 31.000 euros, en tributación individual, o inferior a 54.000 euros, en tributación conjunta.

Cuando la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente esté comprendida entre 31.000 y 35.000 euros, en tributación individual, o entre 54.000 y 58.000 euros, en tributación conjunta, los importes y límites de deducción serán los siguientes:

a) En tributación individual, el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 4.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 31.000).

b) En tributación conjunta, el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 4.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 54.000).

## Letras ac), ad) y ae) del apartado Uno — tercer escalón, de 54.000 a 60.000 euros

Las tres no figuran en la lista de deducciones del apartado Cuatro y llevan su propio perímetro de
renta: el derecho se cierra en 60.000 euros individuales y 78.000 conjuntos, el límite de deducción
queda intacto por debajo de 54.000 y 72.000 euros y entre esos importes y los anteriores se minora
con el mismo esquema de porcentaje. Se transcribe el apartado de la letra ae), el más breve de los
tres; las letras ac) y ad) reproducen la misma fórmula con idénticas cifras.

2.º La suma de la base liquidable general y de la base liquidable del ahorro no debe superar 60.000 euros en tributación individual o 78.000 euros en caso de tributación conjunta. El límite de deducción se aplicará a los contribuyentes cuya suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 54.000 euros en tributación individual, o inferior a 72.000 euros en tributación conjunta.

Cuando la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente esté comprendida entre 54.000 y 60.000 euros en tributación individual, o entre 72.000 y 78.000 euros en tributación conjunta, el importe del límite de deducción será el siguiente:

‒ En tributación individual, el resultado de multiplicar el límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 6.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 54.000).

‒ En tributación conjunta, el resultado de multiplicar el límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 6.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 72.000).

## Artículo 7 — los importes y límites no se multiplican en tributación conjunta

Sin perjuicio de lo dispuesto en los subapartados 1 y 2 del párrafo primero de la letra a, en el párrafo primero de la letra b, en el párrafo primero de la letra c, en el párrafo primero de la letra d, en el punto 2 del párrafo segundo de la letra e, en el punto 3 del párrafo segundo de la letra f, en el párrafo primero de la letra g, en el párrafo primero de la letra h, en el punto 5 del párrafo segundo de la letra n, en el punto 4 del párrafo segundo de la letra ñ, en la subapartado a del párrafo tercero de la letra o, y en el número 3 del párrafo segundo de la letra v del apartado uno del artículo cuarto de esta ley, y salvo que expresamente se disponga otra cosa en la presente ley, los importes y límites cuantitativos de las deducciones en la cuota autonómica establecidos a efectos de la tributación individual se aplicarán en idéntica cuantía en la tributación conjunta, sin que proceda su elevación o multiplicación en función del número de miembros de la unidad familiar.

Las remisiones internas de este artículo están desactualizadas —cita «el punto 5 del párrafo segundo
de la letra n», que no existe, y el punto 5 del párrafo segundo de la letra n) del apartado cuatro no
coincide con el punto 4.º de la misma letra—, así que no sirven como fuente de umbrales ni como
lista de deducciones (ADR 005 §16). Del artículo se toma solo su regla de no multiplicación, que
confirma el Manual práctico de Renta 2025: los importes que publica este módulo son por declaración
y ninguna deducción los eleva por el número de miembros de la unidad familiar.

## Decisiones de modelado

1. **Una sola suma de bases y un solo perímetro.** «La suma de la base liquidable general y de la
   base liquidable del ahorro» es el importe que comparan los tres escalones, y se calcula una vez
   en `combined_taxable_base`. La suma de dos `money` es exacta al céntimo, igual que la comparación
   entre importes, así que no hay conversión ni redondeo que pueda mover una frontera (ADR 003
   §3.b). Las bases llegan de `W1-14` (`TaxableBases`) y la modalidad de `W1-12`
   (`JointFilingReduction`), como declara el contrato del ticket.

2. **Tres escalones, no uno ampliado.** El apartado cuatro fija 30.000 euros individuales y 47.000
   conjuntos para las deducciones que enumera su párrafo primero y 35.000 y 58.000 para la letra d)
   cuando el contribuyente pertenece a una familia numerosa o monoparental de categoría especial;
   las letras ac), ad) y ae) del apartado uno no están en ninguna de las dos listas y llevan su
   propio techo de 60.000 y 78.000 euros. El módulo publica tres pares de salidas independientes
   —límite cumplido y coeficiente— para que ninguna deducción tenga que recalcular su umbral.

3. **Desigualdades del texto y su operador.** «No podrá ser superior a» es `<=`, de modo que el
   importe exacto del techo conserva el derecho (ADR 003 §1.1); el céntimo siguiente lo pierde.
   «Sea inferior a» —el suelo de la minoración— es `<`. La frontera del suelo no cambia ningún
   resultado: en el importe exacto la fórmula del apartado cinco da el 100 % («100 × (1 − 0/3.000)»)
   y el coeficiente sigue siendo 1, que es lo mismo que la aplicación íntegra. En el techo exacto el
   porcentaje es 0, así que el derecho que se conserva en ese punto vale cero, y por encima el
   límite deja de cumplirse. Es el criterio del escalón inferior de un tramo contiguo (ADR 003
   §1.2), y no hay hueco ni solape en ninguna de las tres fronteras.

4. **El coeficiente es una fracción de `[0, 1]` y se calcula íntegro en `decimal`.** Los tres
   porcentajes del texto —«100 × (1 − diferencia / 3.000)», «/ 4.000» y «/ 6.000»— se publican como
   fracción, que es la unidad de todo tipo de Quod (`0,5` es el 50 %; ADR 003 §3.e.2). La diferencia
   se convierte a `decimal`, se divide una sola vez y la conversión a `money` ocurre después, en el
   producto de cada deducción, de modo que este módulo no redondea nada (ADR 003 §3.d.1 y
   `rounding_notes` del backlog). La amplitud del tramo es la misma en las dos modalidades
   —3.000, 4.000 y 6.000 euros— porque las diferencias entre techo y suelo coinciden, y se declara
   como valor único con la cita de los dos pares de cifras.

5. **Las bases negativas no se acotan.** Una base liquidable negativa es un dato legalmente posible
   (arts. 48.a y 50.3 LIRPF conservan el signo) y el módulo no la recorta en `$0`: queda por debajo
   de todos los suelos, de modo que los tres límites se cumplen y los tres coeficientes valen 1. Es
   la clase `negative_money` del ticket. Recortar la base ocultaría la pérdida y falsearía la
   comparación con los umbrales (ADR 003 §4.1).

6. **El llamador decide qué escalón aplica a cada deducción.** El módulo no recibe la deducción ni
   su base: publica los tres pares y es el módulo de cada deducción el que recibe
   `general_income_limit_met` y `deduction_amount_coefficient`, o los de la categoría especial o de
   las letras ac), ad) y ae), como ya hace `Valencia_household_employee_deduction` con las letras
   e), f) y h). El coeficiente minora el límite de deducción y no el resultado (ADR 005 §12), y el
   art. 7 impide multiplicarlo por el número de miembros de la unidad familiar.

7. **Precondiciones.** `filing_mode` es `Fiscal_types.FilingMode` (`Individual` o `Joint`) y las dos
   bases son las del art. 50 LIRPF ya calculadas; un dato fuera de ese dominio es un error de quien
   llama y el módulo no lo corrige ni inventa un resultado (ADR 003 §4.4).

```catala-metadata
declaration scope ValenciaDeductionsIncomeLimits:
  # Art. 4.Cuatro, párrafo primero: «la suma de la base liquidable general y de la base
  # liquidable del ahorro no podrá ser superior a los 30.000 euros, en tributación individual, o
  # a 47.000 euros, en tributación conjunta», para las deducciones que el párrafo enumera.
  input general_taxable_base content money
  input savings_taxable_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 4.Cinco.1: «los importes y límites de deducción se aplicarán a los contribuyentes cuya
  # suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 27.000
  # euros, en tributación individual, o inferior a 44.000 euros, en tributación conjunta», y la
  # minoración proporcional entre esos importes y los del apartado cuatro.
  internal combined_taxable_base content money
  internal general_limit content money
  internal general_phase_out_floor content money
  internal general_phase_out_width content money
  internal high_income_limit content money
  internal high_income_floor content money
  internal high_income_width content money
  internal special_category_limit content money
  internal special_category_floor content money
  internal special_category_width content money
  # Art. 4.Cuatro, párrafo primero y Cinco.1: deducciones que llevan el límite general.
  output general_income_limit_met content boolean
  output deduction_amount_coefficient content decimal
  # Art. 4.Cuatro, párrafo segundo: «cuando el contribuyente pertenezca a una familia numerosa o
  # monoparental de categoría especial, la suma ... no podrá ser superior a 35.000 euros, en
  # tributación individual, o a 58.000 euros, en tributación conjunta»; Cinco.2 la minora entre
  # 31.000 y 35.000 euros (individual) y entre 54.000 y 58.000 (conjunta).
  output special_category_income_limit_met content boolean
  output special_category_deduction_coefficient content decimal
  # Letras ac, ad y ae del apartado uno: «no sea superior a 60.000 euros en tributación
  # individual y a 78.000 euros en caso de tributación conjunta», con el límite de deducción
  # aplicable por debajo de 54.000 y 72.000 euros y la fórmula 100 × (1 – diferencia / 6.000).
  output high_income_limit_met content boolean
  output high_income_deduction_coefficient content decimal
```

```catala
scope ValenciaDeductionsIncomeLimits:
  # Art. 4.Cuatro, párrafos primero y segundo, y Cinco.1 y Cinco.2: el perímetro de los tres
  # escalones es «la suma de la base liquidable general y de la base liquidable del ahorro». Se
  # suma una sola vez: la suma de dos `money` es exacta al céntimo (ADR 003 §3.b) y todos los
  # umbrales se comparan contra ese mismo importe. Las bases liquidables de los arts. 50 y 51
  # pueden ser negativas —los arts. 48.a y 50.3 LIRPF conservan el signo—, y el módulo no las acota
  # en `$0` porque la ley no lo manda para una base (ADR 003 §4.1): una suma negativa se comporta
  # como cualquier importe por debajo del suelo, es decir, límite cumplido y coeficiente íntegro.
  definition combined_taxable_base equals
    general_taxable_base + savings_taxable_base

  # Art. 4.Cuatro, párrafo primero: «no podrá ser superior a los 30.000 euros, en tributación
  # individual, o a 47.000 euros, en tributación conjunta». Es el techo que cierra el derecho de las
  # deducciones que enumera el párrafo.
  definition general_limit equals
    if filing_mode = Individual then $30,000.00 else $47,000.00

  # Art. 4.Cinco.1: «los importes y límites de deducción se aplicarán a los contribuyentes cuya
  # suma … sea inferior a 27.000 euros, en tributación individual, o inferior a 44.000 euros, en
  # tributación conjunta». Es el suelo por debajo del cual no hay minoración alguna.
  definition general_phase_out_floor equals
    if filing_mode = Individual then $27,000.00 else $44,000.00

  # Art. 4.Cinco.1.a) y b): el divisor de la fórmula es 3.000 en las dos modalidades, porque
  # 30.000 − 27.000 y 47.000 − 44.000 valen lo mismo. Es la amplitud del tramo de minoración y no
  # una cifra que dependa de la modalidad de tributación.
  definition general_phase_out_width equals $3,000.00

  # Art. 4.Cuatro, párrafo segundo: «cuando el contribuyente pertenezca a una familia numerosa o
  # monoparental de categoría especial, la suma … no podrá ser superior a 35.000 euros, en
  # tributación individual, o a 58.000 euros, en tributación conjunta». Es un escalón propio de la
  # letra d), no una ampliación del anterior.
  definition special_category_limit equals
    if filing_mode = Individual then $35,000.00 else $58,000.00

  # Art. 4.Cinco.2: el importe de deducción de la categoría especial «se aplicará a los
  # contribuyentes cuya suma … sea inferior a 31.000 euros, en tributación individual, o inferior a
  # 54.000 euros, en tributación conjunta».
  definition special_category_floor equals
    if filing_mode = Individual then $31,000.00 else $54,000.00

  # Art. 4.Cinco.2.a) y b): divisor 4.000 en las dos modalidades, porque 35.000 − 31.000 y
  # 58.000 − 54.000 valen lo mismo.
  definition special_category_width equals $4,000.00

  # Letras ac), ad) y ae) del apartado uno: «no sea superior a 60.000 euros en tributación
  # individual y a 78.000 euros en caso de tributación conjunta». Estas tres letras no están en la
  # lista del apartado cuatro y llevan su propio techo.
  definition high_income_limit equals
    if filing_mode = Individual then $60,000.00 else $78,000.00

  # Letras ac), ad) y ae): «Los límites de deducción se aplicarán a los contribuyentes cuya suma …
  # sea inferior a 54.000 euros, en tributación individual, o inferior a 72.000 euros, en
  # tributación conjunta».
  definition high_income_floor equals
    if filing_mode = Individual then $54,000.00 else $72,000.00

  # Letras ac), ad) y ae): divisor 6.000 en las dos modalidades, porque 60.000 − 54.000 y
  # 78.000 − 72.000 valen lo mismo.
  definition high_income_width equals $6,000.00

  # Art. 4.Cuatro, párrafo primero: «no podrá ser superior a» es `<=` (ADR 003 §1.1), así que los
  # 30.000 euros exactos —47.000 en conjunta— conservan el derecho, aunque el coeficiente del
  # apartado cinco se anule en ese mismo punto, y el céntimo siguiente lo pierde. La comparación es
  # `money` contra `money` y no necesita conversión (ADR 003 §3.b).
  definition general_income_limit_met equals
    combined_taxable_base <= general_limit

  # Art. 4.Cinco.1: por debajo del suelo, «los importes y límites de deducción se aplicarán»
  # íntegros, es decir, coeficiente 1. Por encima del techo del apartado cuatro no hay deducción
  # que minorar y el coeficiente es 0. Entre los dos, el texto manda multiplicar «el importe o
  # límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 ×
  # (1 – el coeficiente resultante de dividir por 3.000 la diferencia entre la suma … y 27.000)»:
  # la diferencia se arrastra en `decimal` y se divide una sola vez, sin redondeo intermedio (ADR
  # 003 §3.d.1), y el porcentaje se publica como fracción de [0, 1] —100 % es `1.0`—, que es la
  # unidad de todo tipo de Quod (ADR 003 §3.e.2). El suelo exacto da 1 porque la diferencia es cero
  # y el techo exacto da 0 porque la diferencia iguala la anchura, de modo que el extremo que el
  # texto deja sin cerrar («inferior a», «comprendida entre») no cambia ningún resultado. El
  # `Decimal.max` no recorta nada que las condiciones no hayan acotado ya: sólo garantiza el
  # intervalo [0, 1] que exige la nota de redondeo del ticket si el dato llegara fuera de contrato
  # (ADR 003 §4.4).
  definition deduction_amount_coefficient equals
    if combined_taxable_base <= general_phase_out_floor then 1.0
    else if combined_taxable_base > general_limit then 0.0
    else Decimal.max of 0.0, (
      1.0 - ((decimal of (combined_taxable_base - general_phase_out_floor))
        / (decimal of general_phase_out_width)))

  # Art. 4.Cuatro, párrafo segundo: el límite de la categoría especial es «no podrá ser superior
  # a 35.000 euros … o a 58.000 euros», con la misma desigualdad no estricta y la misma comparación
  # en `money` (ADR 003 §1.1 y §3.b).
  definition special_category_income_limit_met equals
    combined_taxable_base <= special_category_limit

  # Art. 4.Cinco.2: mismo esquema que el apartado 1 con sus propias cifras —suelo en 31.000 y
  # 54.000 euros, diferencia dividida por 4.000 y techo en el párrafo segundo del apartado cuatro—.
  # La cadena se calcula íntegra en `decimal` y el porcentaje se publica como fracción de [0, 1]
  # (ADR 003 §3.d.1 y §3.e.2).
  definition special_category_deduction_coefficient equals
    if combined_taxable_base <= special_category_floor then 1.0
    else if combined_taxable_base > special_category_limit then 0.0
    else Decimal.max of 0.0, (
      1.0 - ((decimal of (combined_taxable_base - special_category_floor))
        / (decimal of special_category_width)))

  # Letras ac), ad) y ae): «no sea superior a 60.000 euros en tributación individual y a 78.000
  # euros en caso de tributación conjunta» —la ae) añade «no debe superar», la misma desigualdad no
  # estricta—, así que el umbral incluye el importe exacto (ADR 003 §1.1) y la comparación se hace
  # en `money` (ADR 003 §3.b).
  definition high_income_limit_met equals
    combined_taxable_base <= high_income_limit

  # Letras ac), ad) y ae): el límite de deducción se aplica por debajo de 54.000 y 72.000 euros y
  # entre esos importes y los 60.000 y 78.000 se minora con «100 × (1 – el coeficiente resultante
  # de dividir por 6.000 la diferencia entre la suma … y 54.000)». Misma cadena en `decimal`, un
  # solo redondeo y fracción de [0, 1] (ADR 003 §3.d.1 y §3.e.2).
  definition high_income_deduction_coefficient equals
    if combined_taxable_base <= high_income_floor then 1.0
    else if combined_taxable_base > high_income_limit then 0.0
    else Decimal.max of 0.0, (
      1.0 - ((decimal of (combined_taxable_base - high_income_floor))
        / (decimal of high_income_width)))
```
