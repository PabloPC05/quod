> Module LaRioja_deduction_limits
> Using Fiscal_types

# W2-LR-03 — Límite de base liquidable común a las deducciones por hijos, jóvenes y vivienda (art. 32.3, 32.6 y 32.12)

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md`
(Ley 10/2017, de 28 de diciembre, de medidas fiscales y administrativas para la Comunidad Autónoma
de La Rioja; `BOE-A-2017-13750`, commit `6342b51e829deabc0e0147bf848b84ec08e7c152`, fijado en
`sources/MANIFEST.json`), en la redacción consolidada a 29 de octubre de 2026 que da el cuerpo del
fichero fijado. `sources/README.md` no declara ninguna redacción con efectos 1 de enero de 2027 en
la norma riojana: la única nota del ejercicio es la STC 63/2026, de 22 de septiembre, que anula el
art. 32.8, y ese apartado no forma parte de este ticket. Las notas `<small>` de consolidación del
BOE se omiten porque no forman parte del texto articulado.

El *scope* del módulo, `LaRiojaDeductionsIncomeLimits`, es la `catala-metadata` congelada por el
Planner (`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-03`; artículos: La Rioja 32.3, La Rioja
32.6 y La Rioja 32.12; huella
`376a452400d7e0b98e3197eb28902d0d0713f3fd78c49d2d080cbc8f1c9fd750`) y se reproduce aquí sin
cambios:

```catala-metadata
declaration scope LaRiojaDeductionsIncomeLimits:
  # Art. 32.3, 32.6, 32.9, 32.10, 32.11.4 y 32.12.5 de la Ley 10/2017: «Solo podrán aplicarse
  # esta deducción los contribuyentes cuya base liquidable general sometida a tributación,
  # definida en el artículo 50 de la Ley 35/2006 ..., no exceda de 18.030 euros en tributación
  # individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del
  # ahorro sometida a tributación, definida en el artículo 50 antes mencionado, no supere los
  # 1.800 euros».
  input general_taxable_base content money
  input savings_taxable_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal general_base_limit content money
  output income_limit_met content boolean
```

## Artículo 32.3, párrafo cuarto — límite de base liquidable de la deducción del 30 por ciento

Texto literal de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:483`:

Solo podrán aplicarse esta deducción los contribuyentes cuya base liquidable general sometida a tributación, definida en el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro sometida a tributación, definida en el artículo 50 antes mencionado, no supere los 1.800 euros.

## Artículo 32.6, párrafo quinto — el mismo límite de base liquidable

Texto literal de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:517`:

Solo podrán aplicarse esta deducción los contribuyentes cuya base liquidable general sometida a tributación, definida en el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro sometida a tributación, definida en el artículo 50 antes mencionado, no supere los 1.800 euros.

## Artículo 32.12.5 — el mismo límite para la inversión en vivienda habitual de los jóvenes

Texto literal de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:663`:

5\) Que la base liquidable general sometida a tributación del contribuyente, definida en el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro sometida a tributación, definida en dicho artículo 50, no supere los 1.800 euros.

## Decisiones de modelado

1. **Un solo *scope* para el párrafo que se repite.** El mismo párrafo, palabra por palabra, cierra
   seis deducciones del art. 32 —los apartados 3, 6, 9, 10, 11.4 y 12.5—, y el Manual de Renta 2025
   lo reproduce en las seis fichas. Se modela una vez y ningún ticket lo recalcula: dos lecturas
   distintas del mismo límite darían dos deducciones distintas de la misma base liquidable. Cada
   deducción recibe el booleano como `input` (mismo criterio que `W2-CV-03` de la Comunitat
   Valenciana).
2. **El *scope* no calcula bases.** Las recibe de la Oleada 1: `general_taxable_base` y
   `savings_taxable_base` son la base liquidable general (casilla [0500]) y la base liquidable del
   ahorro (casilla [0510]) del art. 50 LIRPF, y `filing_mode` es un dato del llamador, porque la
   modalidad de tributación es una opción del contribuyente (arts. 83 y 84 LIRPF) y
   `JointFilingReduction` (W1-12) la recibe como `input` y no la publica.
3. **Tres umbrales y dos desigualdades no estrictas.** «No exceda de» y «no supere» son `<=` (ADR
   003 §1.1): 18.030,00 euros exactos en individual, 30.050,00 en conjunta y 1.800,00 en la base del
   ahorro conservan el derecho, y el céntimo siguiente lo retira. Los dos límites son
   independientes y se exigen a la vez: la conjunción del texto es «siempre que».
4. **Sin suelo en `$0` para las bases.** El suelo de `$0` de ADR 003 §4.1 alcanza a las deducciones
   y a cada sumando de una deducción, no a una base liquidable: los arts. 48.a y 50.3 LIRPF
   conservan el signo de las bases, y una base negativa se comporta como cualquier importe por
   debajo del umbral, es decir, límite cumplido. Es la clase `negative_money` del ticket y por eso el
   módulo compara el importe recibido sin recortarlo.
5. **Sin excepciones ni importes que redondear.** El precepto no concede ni retira una deducción con
   un `label`/`exception`: solo publica el derecho a aplicarla, de modo que no hay `Conflict` que
   encadenar (AGENTS.md §1.2) ni producto alguno que redondear (ADR 003 §3.d): las tres
   comparaciones son `money` contra `money` y el único importe compuesto, `general_base_limit`, es
   una constante legal elegida por la modalidad.

## Implementación

```catala
scope LaRiojaDeductionsIncomeLimits:
  # Art. 32.3, párrafo cuarto; 32.6, párrafo quinto, y 32.12.5: «no exceda de 18.030 euros en
  # tributación individual o de 30.050 euros en tributación conjunta». El umbral de la base
  # liquidable general depende solo de la modalidad de tributación y es el mismo en las seis
  # deducciones que comparten el párrafo; se publica como interno para que la frontera se lea en el
  # propio umbral.
  definition general_base_limit equals
    if filing_mode = Individual then $18,030.00 else $30,050.00

  # Art. 32.3, 32.6 y 32.12.5: el derecho exige las dos condiciones a la vez, «… siempre que la base
  # liquidable del ahorro sometida a tributación … no supere los 1.800 euros». «No exceda de» y «no
  # supere» son `<=` (ADR 003 §1.1), así que el importe exacto de cada umbral conserva el derecho y
  # el céntimo siguiente lo retira. Las dos comparaciones son `money` contra `money`, sin conversión
  # ni redondeo (ADR 003 §3.b), y el importe de cada base se compara con su signo: los arts. 48.a y
  # 50.3 LIRPF lo conservan y una base negativa está por debajo de cualquier umbral positivo, que es
  # la clase `negative_money`. No hay `under condition` sobre estas dos condiciones, así que no hay
  # `not` que justificar (AGENTS.md §1.2).
  definition income_limit_met equals
    (general_taxable_base <= general_base_limit)
    and (savings_taxable_base <= $1,800.00)
```
