> Module Pf_other_income_withholding

# W4-PF-05 — Importe de las retenciones sobre derechos de imagen, restantes rentas del art. 75.2.b), premios y derechos de suscripción

Modela los tres *scopes* congelados por el Planner (`docs/wave4_backlog/pagos_a_cuenta.json`,
ticket `W4-PF-05`; artículos RIRPF 99 y RIRPF 101). El módulo **no** reconstruye ningún
porcentaje: los tipos del 24, 19, 15 y 7 por ciento se consumen ya calculados de
`Withholdings.FixedWithholdings` (W1-18) como `withholding_rate` (`decimal`), y lo que aquí se
calcula es la base de retención y el importe de la retención, que es lo único que los apartados
modelados dejan pendiente de cálculo.

Vigencia: ejercicio 2026. Los arts. 99 y 101.1 y 101.2 RIRPF se copian de
`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md`, la norma fijada en `sources/MANIFEST.json`. Los
tipos que la Ley fija en paralelo para estas mismas rentas (arts. 101.6, 101.7, 101.9 y 101.10
LIRPF) se copian de la instantánea pre2027
`sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md`, que es la redacción
vigente durante el ejercicio (`sources/README.md`, campo `use_for` del `MANIFEST`). No se
reproducen las notas editoriales de consolidación del BOE, que no son Derecho aplicable.

Fuera de alcance, sin cómputo: el art. 99.2 RIRPF (aprovechamientos forestales de los vecinos en
montes públicos, con el mismo tipo y la misma base que el art. 99.1), los arts. 96 y 97 RIRPF
(instituciones de inversión colectiva, cuyo importe depende del valor liquidativo de las
participaciones), el art. 101.3 LIRPF (obras literarias, W1-18), el art. 101.10 LIRPF en su
segundo párrafo (atrasos imputables a ejercicios anteriores, W1-18) y el art. 106 RIRPF (ingreso a
cuenta sobre rentas satisfechas en especie). Las casillas de los Modelos 190 y 111 se aprueban por
Orden ministerial, que no está en `sources/`: el ticket modela el importe de la retención, no las
casillas.

```catala-metadata
declaration scope PfImageRightsAndOtherIncomeWithholding:
  # Art. 101.1 RIRPF: 24 por ciento sobre los ingresos íntegros satisfechos por la cesión del
  # derecho a la explotación del derecho de imagen. Art. 101.2: 19 por ciento sobre los ingresos
  # íntegros satisfechos de los restantes conceptos del art. 75.2.b), con el 15 por ciento de la
  # propiedad intelectual y el 7 por ciento de sus anticipos a cuenta. El porcentaje se consume de
  # Withholdings.FixedWithholdings (W1-18): este scope solo fija la base y el importe.
  input gross_income_paid content money
  input withholding_rate content decimal
  output withholding_base content money
  output withholding_amount content money

declaration scope PfPrizesWithholding:
  # Art. 99.1 RIRPF: la retención sobre los premios en metálico es del 19 por ciento de su importe.
  # Art. 75.3.f): no existe obligación de retener cuando la base de retención no sea superior a
  # 300 euros o cuando el premio proceda de juegos organizados al amparo del Real Decreto-ley
  # 16/1977.
  input prize_amount content money
  input withholding_rate content decimal
  input prize_under_ley_16_1977_gaming_regulation content boolean
  internal retention_excluded content boolean
  output retention_required content boolean
  output withholding_base content money
  output withholding_amount content money

declaration scope PfSubscriptionRightsWithholding:
  # Art. 99.3 RIRPF: 19 por ciento sobre el importe obtenido en la operación o, cuando el obligado
  # a practicar la retención sea la entidad depositaria, sobre el importe recibido por ésta para su
  # entrega al contribuyente.
  input amount_obtained_in_the_operation content money
  input amount_received_by_depositary_entity content money
  input withholding_obligor_is_depositary_entity content boolean
  input withholding_rate content decimal
  output withholding_base content money
  output withholding_amount content money
```

Contrato de las entradas, con su cita:

- `withholding_rate` (los tres *scopes*): tipo de retención ya determinado por
  `Withholdings.FixedWithholdings` (W1-18) —24 por ciento del art. 101.1 RIRPF y del art. 101.10
  LIRPF; 19 por ciento del art. 99.1 y del art. 99.3 RIRPF, del art. 101.2 RIRPF y del art. 101.7
  LIRPF; 15 por ciento de la propiedad intelectual del art. 101.2 RIRPF, párrafo segundo; 7 por
  ciento de los anticipos a cuenta de derechos de autor del mismo párrafo—. El llamador lo entrega
  como `decimal` y este módulo no lo reconstruye ni lo acota.
- `gross_income_paid`: «los ingresos íntegros satisfechos» sobre los que los arts. 101.1 y 101.2
  RIRPF mandan aplicar el tipo, sin exclusiones ni minoraciones. Es la base de retención de ambos
  apartados.
- `prize_amount`: importe del premio en metálico del art. 99.1 RIRPF, que es su base de retención
  («el 19 por ciento de su importe»). El umbral de 300 euros del art. 75.3.f) se compara contra
  este importe y no contra la retención resultante.
- `prize_under_ley_16_1977_gaming_regulation`: el llamador acredita que el premio procede de
  «juegos organizados al amparo de lo previsto en el Real Decreto-ley 16/1977, de 25 de febrero
  [...] y demás normativa estatal y autonómica sobre el juego» (art. 75.3.f RIRPF). Es un hecho
  administrativo que el módulo no califica.
- `amount_obtained_in_the_operation`: «el importe obtenido en la operación» de transmisión de
  derechos de suscripción (art. 99.3 RIRPF), primera de las dos bases alternativas.
- `amount_received_by_depositary_entity`: «el importe recibido por ésta para su entrega al
  contribuyente» (art. 99.3 RIRPF), la base que sustituye a la anterior cuando el obligado a
  practicar la retención es la entidad depositaria.
- `withholding_obligor_is_depositary_entity`: el llamador acredita cuál de los dos obligados del
  art. 99.3 RIRPF practica la retención («en el caso de que el obligado a practicarla sea la
  entidad depositaria»). Selecciona la base; no es un supuesto de máximo ni de mínimo.

Decisiones de modelado:

1. **La base de retención de los arts. 101.1 y 101.2 es el importe íntegro satisfecho.** Los dos
   apartados aplican el tipo «sobre los ingresos íntegros satisfechos», sin exclusiones ni
   minoraciones, de modo que el *scope* publica `withholding_base` igual a la entrada y concentra
   el cálculo en el producto.
2. **Un solo redondeo.** `withholding_amount` es un único producto `money * decimal` sobre la base
   ya fijada; no hay dos operaciones encadenadas sobre `money` ni un `internal ... content money`
   intermedio (`ADR 003` §3.d).
3. **El umbral de 300 euros del art. 75.3.f) se compara en `money` con `money`** y con `<=`, que es
   la lectura de «no sea superior a» (`ADR 003` §1.1 y §3.b). La exclusión se modela como una sola
   condición positiva encadenada con `label`/`exception`, nunca con `not` en la regla base
   (`AGENTS.md` §1.2; `ADR 003` §4.3): la regla base es «no hay exclusión» y cada supuesto legal del
   art. 75.3.f) es su excepción.
4. **Las dos bases del art. 99.3 no son concurrentes.** La ley elige una según quién sea el
   obligado a retener, de modo que el *scope* selecciona con el booleano del llamador y no toma el
   máximo ni el mínimo de las dos.
5. **Sin base no hay importe.** Cuando el art. 75.3.f) excluye la retención, la base y el importe
   son `$0` y `retention_required` es `false`; el precepto no configura una renta negativa sino la
   ausencia de la obligación.
6. **El signo de la base se conserva.** Ninguno de los artículos modelados acota la base a cero; un
   importe satisfecho negativo es un dato fuera de dominio del llamador y se documenta como tal, sin
   enmascararlo con `Money.max` (`ADR 003` §4.1 y §4.4; `ADR 023` §2).

## 1. Artículo 75 RIRPF — hecho de sujeción y exclusiones de las rentas modeladas

### Artículo 75. Rentas sujetas a retención o ingreso a cuenta.

Apartado 2, letra b), que sujeta a retención las rentas de las que se ocupan los arts. 99 y 101
RIRPF, y apartado 3, letra f), que excluye de la obligación los premios de juegos amparados por el
Real Decreto-ley 16/1977 y los que no superan 300 euros de base:

b) Los rendimientos procedentes de la propiedad intelectual, industrial, de la prestación de asistencia técnica, del arrendamiento de bienes muebles, negocios o minas, del subarrendamiento sobre los bienes anteriores y los procedentes de la cesión del derecho a la explotación del derecho de imagen.

f) Los premios que se entreguen como consecuencia de juegos organizados al amparo de lo previsto en el Real Decreto-ley 16/1977, de 25 de febrero, por el que se regulan los aspectos penales, administrativos y fiscales de los juegos de suerte, envite o azar y apuestas, y demás normativa estatal y autonómica sobre el juego, así como aquellos cuya base de retención no sea superior a 300 euros.

La letra f) contiene las dos exclusiones que el art. 99.1 RIRPF necesita para calcular el importe
del premio: la del juego regulado por el Real Decreto-ley 16/1977 y la del umbral de 300 euros. El
resto de las letras del apartado 2 y los demás supuestos del apartado 3 corresponden a rentas que
no pertenecen a este ticket.

## 2. Artículo 99 RIRPF — premios en metálico y derechos de suscripción

### Artículo 99. Importe de las retenciones sobre otras ganancias patrimoniales.

1\. La retención a practicar sobre los premios en metálico será del 19 por ciento de su importe.

2\. La retención a practicar sobre las ganancias patrimoniales derivadas de los aprovechamientos forestales de los vecinos en montes públicos será del 19 por ciento de su importe.

3\. La retención a practicar sobre las ganancias patrimoniales derivadas de la transmisión de derechos de suscripción será el 19 por ciento sobre el importe obtenido en la operación o, en el caso de que el obligado a practicarla sea la entidad depositaria, sobre el importe recibido por ésta para su entrega al contribuyente.

El apartado 1 fija la retención sobre los premios en metálico en el 19 por ciento «de su importe»,
es decir, sobre el propio importe del premio, que es su base de retención. El apartado 3 fija la de
las ganancias por transmisión de derechos de suscripción sobre una de dos bases alternativas, según
quién sea el obligado a practicarla. El apartado 2 queda fuera del ticket: su base y su tipo son
los del apartado 1 y su hecho es un aprovechamiento comunal que no añade ninguna magnitud nueva.

## 3. Artículo 101 RIRPF — derechos de imagen y restantes rentas del art. 75.2.b)

### Artículo 101. Importe de las retenciones sobre derechos de imagen y otras rentas.

1\. La retención a practicar sobre los rendimientos procedentes de la cesión del derecho a la explotación del derecho de imagen, cualquiera que sea su calificación, será el resultado de aplicar el tipo de retención del 24 por ciento sobre los ingresos íntegros satisfechos.

2\. La retención a practicar sobre los rendimientos de los restantes conceptos previstos en el artículo 75.2.b) de este reglamento, cualquiera que sea su calificación, será el resultado de aplicar el tipo de retención del 19 por ciento sobre los ingresos íntegros satisfechos.

No obstante, el porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes de la propiedad intelectual, cualquiera que sea su calificación, será del 15 por ciento¸ salvo cuando resulte de aplicación el tipo del 7 por ciento previsto en el número 4.º del apartado 1 del artículo 80 o en la letra d) del apartado 1 del artículo 95 de este reglamento. Igualmente, dicho porcentaje será del 7 por ciento cuando se trate de anticipos a cuenta derivados de la cesión de la explotación de derechos de autor que se vayan a devengar a lo largo de varios años.

El apartado 1 grava con el 24 por ciento la cesión del derecho a la explotación del derecho de
imagen y el apartado 2 hace lo propio con el 19 por ciento sobre los restantes conceptos del
art. 75.2.b). El párrafo segundo del apartado 2 reduce el porcentaje de la propiedad intelectual al
15 por ciento y lo baja al 7 por ciento en los dos supuestos que enumera. Los tres porcentajes los
fija `Withholdings.FixedWithholdings` (W1-18) con las clases `ImageExploitationRights`,
`IndustrialPropertyTechnicalAssistanceAndMovablePropertyLease` e `IntellectualPropertyRights`: este
módulo recibe el tipo ya resuelto y no reinterpreta las circunstancias del párrafo segundo.

## 4. Artículos 101.6, 101.7, 101.9 y 101.10 LIRPF — los mismos tipos en la Ley

### Artículo 101. Importe de los pagos a cuenta.

Apartados 6, 7, 9 y 10, que fijan en la Ley los porcentajes que el Reglamento aplica a estas
rentas:

6\. El porcentaje de pagos a cuenta sobre las ganancias patrimoniales derivadas de las transmisiones o reembolsos de acciones y participaciones de instituciones de inversión colectiva será del 19 por ciento.

No se aplicará retención cuando no proceda computar la ganancia patrimonial, de acuerdo con lo previsto en el artículo 94.1.a) de esta Ley.

El porcentaje de retención e ingreso a cuenta sobre las ganancias patrimoniales derivadas de los aprovechamientos forestales de los vecinos en montes públicos que reglamentariamente se establezcan, será del 19 por 100.

El porcentaje de retención e ingreso a cuenta sobre las ganancias patrimoniales derivadas de la transmisión de derechos de suscripción será el 19 por ciento.

7\. El porcentaje de retención e ingreso a cuenta sobre los premios que se entreguen como consecuencia de la participación en juegos, concursos, rifas o combinaciones aleatorias, estén o no vinculadas a la oferta, promoción o venta de determinados bienes, productos o servicios, será del 19 por ciento.

9\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes de la propiedad industrial, de la prestación de asistencia técnica, del arrendamiento de bienes muebles, negocios o minas y del subarrendamiento sobre los bienes anteriores, cualquiera que sea su calificación, será del 19 por ciento.

El porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes de la propiedad intelectual, cualquiera que sea su calificación, será del 15 por ciento¸ salvo cuando resulte de aplicación el tipo del 7 por ciento previsto en los apartados 3 y 5 de este artículo. Igualmente, dicho porcentaje será del 7 por ciento cuando se trate de anticipos a cuenta derivados de la cesión de la explotación de derechos de autor que se vayan a devengar a lo largo de varios años.

10\. El porcentaje de retención e ingreso a cuenta sobre los rendimientos procedentes de la cesión del derecho a la explotación del derecho de imagen, cualquiera que sea su calificación, será el 24 por ciento. El porcentaje de ingreso a cuenta en el supuesto previsto en el artículo 92.8 de esta Ley será del 19 por ciento.

Los apartados 6, 7, 9 y 10 LIRPF confirman el 19 por ciento de los premios y de los derechos de
suscripción, el 19 por ciento de la propiedad industrial, de la asistencia técnica y del
arrendamiento de bienes muebles, el 15 y el 7 por ciento de la propiedad intelectual y el 24 por
ciento de la cesión del derecho a la explotación del derecho de imagen. No se modelan aquí: el
porcentaje es la entrada `withholding_rate` y su determinación pertenece a
`Withholdings.FixedWithholdings` (W1-18), que ya los fija en el mismo módulo.

## 5. Modelo

### 5.1. Derechos de imagen y restantes rentas del art. 75.2.b) (`PfImageRightsAndOtherIncomeWithholding`)

```catala
scope PfImageRightsAndOtherIncomeWithholding:
  # Art. 101.1 y 101.2 RIRPF: la retención es «el resultado de aplicar el tipo de retención [...]
  # sobre los ingresos íntegros satisfechos». Ningún apartado de los modelados excluye conceptos
  # ni minora la base, de modo que la base de retención es el propio importe satisfecho.
  definition withholding_base equals gross_income_paid

  # Art. 101.1: 24 por ciento sobre los ingresos íntegros satisfechos de la cesión del derecho a la
  # explotación del derecho de imagen; art. 101.2: 19 por ciento de los restantes conceptos del
  # art. 75.2.b); párrafo segundo: 15 por ciento de la propiedad intelectual y 7 por ciento de sus
  # anticipos a cuenta. El tipo llega resuelto desde Withholdings.FixedWithholdings (W1-18), así que
  # el importe es un único producto `money * decimal` con un solo redondeo al céntimo
  # (ADR 003 §3.d).
  definition withholding_amount equals withholding_base * withholding_rate
```

### 5.2. Premios en metálico (`PfPrizesWithholding`)

```catala
scope PfPrizesWithholding:
  # Art. 75.3.f) RIRPF: la regla es que el premio está sujeto; las dos exclusiones del precepto
  # —«juegos organizados al amparo de lo previsto en el Real Decreto-ley 16/1977 [...] y demás
  # normativa estatal y autonómica sobre el juego» y «aquellos cuya base de retención no sea
  # superior a 300 euros»— entran como excepciones encadenadas de esa regla y nunca como negación
  # de la condición base (AGENTS.md §1.2; ADR 003 §4.3). Las dos pueden concurrir sin conflicto:
  # la segunda es excepción de la primera y las dos llevan al mismo resultado.
  label prize_retention_not_excluded_art_75_3_f
  definition retention_excluded equals false

  label prize_retention_excluded_ley_16_1977_art_75_3_f
  exception prize_retention_not_excluded_art_75_3_f
  definition retention_excluded
  under condition prize_under_ley_16_1977_gaming_regulation
  consequence equals true

  label prize_retention_excluded_base_not_over_300_art_75_3_f
  exception prize_retention_excluded_ley_16_1977_art_75_3_f
  definition retention_excluded
  under condition prize_amount <= $300
  consequence equals true

  # Art. 75.3.f) RIRPF: «No existirá obligación de practicar retención o ingreso a cuenta» en los
  # supuestos excluidos.
  definition retention_required equals not (retention_excluded)

  # Art. 99.1 RIRPF: la retención es «el 19 por ciento de su importe». La base de retención es el
  # importe del premio y no la retención resultante, que es sobre lo que opera el umbral de 300
  # euros del art. 75.3.f).
  label prize_withholding_base_art_99_1
  definition withholding_base equals prize_amount

  # Art. 75.3.f) RIRPF: sin obligación de retener no hay base de retención. El precepto no permite
  # una base negativa: la exclusión se publica como base nula, no como resta de la renta.
  label no_prize_withholding_base_art_75_3_f
  exception prize_withholding_base_art_99_1
  definition withholding_base
  under condition retention_excluded
  consequence equals $0

  # Art. 99.1 RIRPF: 19 por ciento (el tipo entra como `withholding_rate`) sobre la base de
  # retención, en un único producto `money * decimal` (ADR 003 §3.d).
  definition withholding_amount equals withholding_base * withholding_rate
```

### 5.3. Derechos de suscripción (`PfSubscriptionRightsWithholding`)

```catala
scope PfSubscriptionRightsWithholding:
  # Art. 99.3 RIRPF: la retención se practica «sobre el importe obtenido en la operación». Es la
  # base general y la única que existe cuando el obligado a practicarla no es la entidad
  # depositaria.
  label subscription_rights_base_art_99_3
  definition withholding_base equals amount_obtained_in_the_operation

  # Art. 99.3 RIRPF: «o, en el caso de que el obligado a practicarla sea la entidad depositaria,
  # sobre el importe recibido por ésta para su entrega al contribuyente». Las dos bases no son
  # concurrentes: la ley elige una según el obligado, así que no se toma el máximo ni el mínimo de
  # las dos (ADR 003 §1.1).
  label depositary_entity_base_art_99_3
  exception subscription_rights_base_art_99_3
  definition withholding_base
  under condition withholding_obligor_is_depositary_entity
  consequence equals amount_received_by_depositary_entity

  # Art. 99.3 RIRPF: el 19 por ciento sobre la base elegida, en un único producto `money * decimal`
  # (ADR 003 §3.d). El signo de la base se conserva: el precepto no la acota a cero (ADR 003 §4.1).
  definition withholding_amount equals withholding_base * withholding_rate
```
