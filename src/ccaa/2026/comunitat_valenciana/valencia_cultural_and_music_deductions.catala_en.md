> Module Valencia_cultural_and_music_deductions
> Using Fiscal_types

# W2-CV-18 — Deducción por abonos culturales y por gastos de fomento y formación musical (art. 4.Uno.x, 4.Uno.ae)

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(Ley 13/1997, de 23 de diciembre, del tramo autonómico del Impuesto sobre la Renta de las Personas
Físicas y restantes tributos cedidos de la Comunitat Valenciana; `BOE-A-1998-8202`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`, fijado en `sources/MANIFEST.json`). Es la redacción
vigente en el ejercicio 2026. Las notas `<small>` de consolidación del BOE se omiten porque no
forman parte del texto articulado.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-18`; artículos Valencia 4.Uno.x y
Valencia 4.Uno.ae; huella
`2d15251179111a9473bf4ffe31a6b602d449ade54e4e7c6fba10096382503f0b`) y se reproducen aquí sin
cambios.

Decisiones de modelado:

1. **La letra x) exige «rentas inferiores a 50.000 €», un umbral estricto.** La renta es «la suma
   de su base liquidable general y de su base liquidable del ahorro», que llega ya sumada en
   `combined_taxable_base`. «Inferiores a» es `<` (ADR 003 §1.1): a los 50.000,00 euros exactos no
   hay deducción y el céntimo anterior sí la conserva. La comparación es `money` contra `money` y
   no necesita conversión (ADR 003 §3.b).

2. **La base de la letra x) es el menor del gasto y los 165 euros.** «La base máxima de la
   deducción a estos efectos será de 165 € por periodo impositivo» recorta el importe sobre el que
   se aplica el 21 %. `Money.min` sobre importes ya en `money` no redondea (ADR 003 §3.b), y el
   suelo `$0` cubre un gasto negativo, que está fuera de dominio del llamador (ADR 003 §4.1).

3. **El 21 % de la letra x) se compone en `decimal` y se convierte a `money` una sola vez.** El
   producto se queda en `decimal` hasta la conversión final, que es el único redondeo de la cadena
   (ADR 003 §3.d.1 y `rounding_notes` del ticket). La salida se acota en `$0` (ADR 003 §4.1).

4. **La letra ae) deduce el gasto con un límite de 150 euros, no un porcentaje.** «Por las
   cantidades satisfechas ... con el límite de 150 euros»: la base es el gasto satisfecho y el tope
   es la cuantía fija de 150. Por tanto la deducción es `min(gasto prorrateado; 150 × coeficiente)`,
   sin tipo porcentual alguno. El límite de 150 euros no es un porcentaje con límite en euros de los
   que enumera el ADR 005 §12: es una cuantía tope a la que se aplica la minoración del art. 4.Cinco
   de la misma forma que a los demás límites, es decir, el coeficiente multiplica el límite.

5. **El coeficiente del art. 4.Cinco minora el límite de 150, no el resultado ya calculado.** El
   párrafo de la letra ae) dice literalmente «el importe del límite de deducción será ... el
   resultado de multiplicar el límite de deducción por un porcentaje» (ADR 005 §12), de modo que
   `min(gasto; 150 × coeficiente)` es la lectura correcta y no `min(gasto; 150) × coeficiente`.
   `high_income_limit_met` y `high_income_deduction_coefficient` son datos que publica
   `Valencia_deduction_limits` (`W2-CV-03`): este módulo no recalcula los umbrales de 60.000,
   54.000, 78.000 ni 72.000 euros, solo los aplica.

6. **El reparto del número 3.º se hace sobre la base, no sobre el límite.** «El límite de deducción
   se establecerá por contribuyente ... la base de la deducción se prorrateará entre ellos por
   partes iguales»: el tope de 150 euros es por contribuyente y no se divide, mientras que el gasto
   se reparte en `decimal` por `1 / contribuyentes` y se convierte a `money` una sola vez
   (ADR 003 §3.d.1 y §3.e.2). El divisor se blinda con `Integer.max of (n, 1)`.

7. **Fracciones acotadas en `[0, 1]`.** `sharing_share` y el coeficiente de minoración se acotan
   por separado en `[0, 1]`; así un dato fuera de contrato no convierte ni el reparto ni el límite
   en un importe negativo (ADR 003 §3.e.2 y §4.4). El suelo `$0` de la salida completa la cota de
   la deducción (ADR 003 §4.1).

8. **Sin `label` ni `exception`.** Cada `scope` tiene una regla de cálculo con su requisito de renta
   y no hay dos preceptos que se excluyan, así que no hay `Conflict` que silenciar con condiciones
   negativas artificiales (`AGENTS.md` §1.2). El requisito de renta se modela con un `if` positivo
   sobre el booleano que publica `W2-CV-03`.

9. **Las entidades y los medios de pago los acredita el llamador.** Que los abonos sean de empresas
   o instituciones adheridas al convenio con Culturarts, que los gastos de la letra ae) encajen en
   las letras a) a e) del número 1.º y que se hayan abonado por los medios de la disposición
   adicional decimosexta son hechos que el llamador confirma al entregar el importe, y el módulo no
   los reconstruye (ADR 003 §4.2).

```catala-metadata
declaration scope ValenciaCulturalVoucherDeduction:
  # Art. 4.Uno.x): «Los contribuyentes con rentas inferiores a 50.000 € podrán deducirse el 21 %
  # de las cantidades satisfechas por la adquisición de abonos culturales ... La base máxima de la
  # deducción a estos efectos será de 165 € por periodo impositivo».
  input culture_voucher_amount content money
  # «se entenderá por renta del contribuyente que adquiera los abonos culturales la suma de su
  # base liquidable general y de su base liquidable del ahorro».
  input combined_taxable_base content money
  internal deductible_voucher_amount content money
  output cultural_voucher_deduction content money

declaration scope ValenciaMusicalEducationDeduction:
  # Art. 4.Uno.ae): «Por las cantidades satisfechas en el período impositivo para sufragar los
  # siguientes gastos vinculados con el fomento y formación musicales, con el límite de 150 euros».
  input musical_expenses_amount content money
  # Número 2.º: «La suma de la base liquidable general y de la base liquidable del ahorro no debe
  # superar 60.000 euros en tributación individual o 78.000 euros en caso de tributación conjunta.
  # El límite de deducción se aplicará a los contribuyentes cuya suma ... sea inferior a 54.000
  # euros en tributación individual, o inferior a 72.000 euros en tributación conjunta».
  input high_income_limit_met content boolean
  input high_income_deduction_coefficient content decimal
  # Número 3.º: «El límite de deducción se establecerá por contribuyente ... Cuando dos
  # contribuyentes declarantes tengan derecho ... la base de la deducción se prorrateará entre
  # ellos por partes iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  internal deductible_musical_amount content money
  output musical_education_deduction content money
```

## Artículo 4, apartado Uno, letra x) — abonos culturales

El bloque que el Planner etiquetó `abonos_culturales`
(`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:628-630`) fija el umbral de renta, el
tipo del 21 por cien y la base máxima de 165 euros:

x) Deducción por cantidades destinadas a abonos culturales.

Los contribuyentes con rentas inferiores a 50.000 € podrán deducirse el 21 % de las cantidades satisfechas por la adquisición de abonos culturales de empresas o instituciones adheridas al convenio específico suscrito con Culturarts Generalitat sobre el Abono Cultural Valenciano. A estos efectos, se entenderá por renta del contribuyente que adquiera los abonos culturales la suma de su base liquidable general y de su base liquidable del ahorro. La base máxima de la deducción a estos efectos será de 165 € por periodo impositivo.

## Artículo 4, apartado Uno, letra ae) — fomento y formación musical

El bloque que el Planner etiquetó `formacion_musical`
(`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:746-762`) fija el límite de 150 euros,
las cinco clases de gasto y el perímetro de renta con su minoración:

ae) Por las cantidades satisfechas en el período impositivo para sufragar los siguientes gastos vinculados con el fomento y formación musicales, con el límite de 150 euros.

1.º Darán derecho a la práctica de la deducción:

a) Las tasas y cuotas satisfechas por enseñanzas de música a conservatorios y escuelas de Música, o de Música y Danza inscritos en el Registro de centros docentes de la Comunitat Valenciana, tanto públicos como privados.

b) Las cuotas satisfechas por las personas socias de sociedades musicales integradas en la Federación de Sociedades Musicales de la Comunitat Valenciana.

c) Los gastos vinculados a la formación y perfeccionamiento musicales, incluyendo másteres, cursos y seminarios, impartidos por centros oficiales de enseñanza.

d) La compra de instrumentos y partituras en el marco de las actividades de formación o divulgación de la música desarrolladas por los centros a los que se refieren las letras anteriores. No será deducible la parte de los gastos financiados con subvenciones públicas.

e) La compra de entradas para la asistencia a conciertos de música organizados por las entidades a que se refieren las letras a) y b) anteriores.

2.º La suma de la base liquidable general y de la base liquidable del ahorro no debe superar 60.000 euros en tributación individual o 78.000 euros en caso de tributación conjunta. El límite de deducción se aplicará a los contribuyentes cuya suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 54.000 euros en tributación individual, o inferior a 72.000 euros en tributación conjunta.

Cuando la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente esté comprendida entre 54.000 y 60.000 euros en tributación individual, o entre 72.000 y 78.000 euros en tributación conjunta, el importe del límite de deducción será el siguiente:

El número 3.º del mismo precepto
(`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:768`) fija el límite por contribuyente
y el reparto de la base entre dos declarantes:

3.º El límite de deducción se establecerá por contribuyente, y los desembolsos podrán ir destinados a gastos realizados por el contribuyente, su cónyuge y aquellas personas que den derecho a la aplicación de los mínimos familiares por descendientes. Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción por el hecho de desembolsar los gastos relacionados con la adquisición de bienes o servicios destinados a otras personas, la base de la deducción se prorrateará entre ellos por partes iguales.

```catala
scope ValenciaCulturalVoucherDeduction:
  # Art. 4.Uno.x): «Los contribuyentes con rentas inferiores a 50.000 € podrán deducirse el 21 %».
  # «Inferiores a» es `<`, así que los 50.000,00 euros exactos ya no dan derecho y el céntimo
  # anterior sí (ADR 003 §1.1). La base de la deducción es el gasto con «la base máxima ... de
  # 165 € por periodo impositivo», acotada en `$0` porque un gasto negativo está fuera de dominio
  # del llamador (ADR 003 §4.1).
  definition deductible_voucher_amount equals
    if combined_taxable_base < $50,000.00 then
      Money.max of $0, (Money.min of culture_voucher_amount, $165.00)
    else $0.00

  # Art. 4.Uno.x): el 21 % se compone en `decimal` sobre la base ya topada y se convierte a `money`
  # una sola vez (ADR 003 §3.d.1); la salida se acota en `$0` (ADR 003 §4.1).
  definition cultural_voucher_deduction equals
    Money.max of $0,
      ($1.00 * ((decimal of deductible_voucher_amount) * 21%))
```

```catala
scope ValenciaMusicalEducationDeduction:
  # Art. 4.Uno.ae).3.º: la base «se prorrateará entre ellos por partes iguales». Se calcula en
  # `decimal` para arrastrarla hasta el único redondeo de la cadena y el divisor se blinda con
  # `Integer.max of (n, 1)` porque el reparto es una precondición del llamador (ADR 003 §3.e.2 y
  # §4.4); la fracción se acota en `[0, 1]` (ADR 003 §3.e.2).
  definition sharing_share equals
    Decimal.max of 0.0,
      (Decimal.min of 1.0,
        (1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))))

  # Art. 4.Uno.ae): sin el requisito de renta del número 2.º no hay deducción. Con él, la base es
  # el gasto satisfecho prorrateado entre los declarantes con derecho y el límite es «el límite de
  # deducción ... multiplicar el límite de deducción por un porcentaje» (ADR 005 §12): 150 euros
  # minorados por el coeficiente del art. 4.Cinco. «El límite ... se establecerá por contribuyente»
  # (número 3.º), de modo que el tope no se divide. La cadena se queda en `decimal` y se convierte
  # a `money` una sola vez (ADR 003 §3.d.1); el coeficiente se acota en `[0, 1]` y la salida en
  # `$0` (ADR 003 §3.e.2 y §4.1).
  definition deductible_musical_amount equals
    if high_income_limit_met then
      let capped_limit equals (decimal of $150.00)
        * (Decimal.min of 1.0, (Decimal.max of 0.0, high_income_deduction_coefficient)) in
      let prorated_base equals
        (decimal of (Money.max of $0, musical_expenses_amount)) * sharing_share in
      Money.max of $0,
        ($1.00 * (Decimal.max of 0.0, (Decimal.min of prorated_base, capped_limit)))
    else $0.00

  # Art. 4.Uno.ae): la deducción es la base prorrateada topada por el límite minorado.
  definition musical_education_deduction equals
    deductible_musical_amount
```
