# ADR-038: Recongelado de `W5-ISD-02` y `W5-ISD-GA-02`, umbral sin ancla de `W5-ISD-GA-03` y contrato de `W5-ISD-GA-01`

- **Fecha:** 2026-12-15
- **Estado:** Aceptado
- **Artículos afectados:** ISD arts. 3.2 y 5.b) (Ley 29/1987); Decreto Legislativo 1/2011 de Galicia,
  arts. 8.Dos.1, 8.Uno, 8.Cuatro (párrafo cuarto), 8.Cinco, 8.Siete y 8.Nueve.
- **Fuentes:** `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
  `ecc4d995586c21893790b4a1b83594d88cdb9b58`) y `sources/ccaa/2026/galicia/BOE-A-2011-18161.md`
  (BOE-A-2011-18161, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`), las dos fijadas en
  `sources/MANIFEST.json`. No se usa ninguna fuente no autorizada ni consulta no documentada.

## Contexto y ambigüedad detectada

`docs/AUDIT_W5_ISD_2026-12-15.md` dejó seis de los once módulos de la tanda en `pendiente` con el motivo
escrito. Cuatro de esos motivos no son defectos del código sino huecos del contrato congelado por el
Planner (hallazgos H-1, H-2, H-3 y la duda media de `W5-ISD-GA-01`), y el quinto es un defecto de los
tests del Oracle (H-4). Este ADR resuelve los cuatro huecos de contrato en su origen —el fragmento
`docs/wave5_backlog/isd_donaciones.json`— y deja el quinto a un ticket de tests, sin ampliar el alcance
de la tanda: no entra ninguna adquisición `mortis causa` (art. 3.1.a) y no se declara nada ante la AEAT.

## Parte 1 — `W5-ISD-02`: la no sujeción del art. 3.2 se declara, no se disfraza

**La pregunta.** `IsdDonationTaxpayerKind` solo tenía dos valores, `DoneeOrFavouredParty` y
`MinorDescendantUnderArticle4Two`. Con un donatario persona jurídica, `obligation_to_pay_tax` salía
`false` —la condición del art. 5, «cuando sean personas físicas»— pero `taxpayer_kind` seguía
publicando `DoneeOrFavouredParty`: una categoría falsa, porque ahí no hay contribuyente.

**El texto.**

> «2. Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por personas
> jurídicas, no están sujetos a este impuesto y se someterán al Impuesto sobre Sociedades.»
> (`sources/isd_29_1987/2026/BOE-A-1987-28141.md:130`)

> «Estarán obligados al pago del Impuesto a título de contribuyentes, cuando sean personas físicas:
> [...] b) En las donaciones y demás transmisiones lucrativas «inter vivos» equiparables, el donatario
> o el favorecido por ellas.» (`:152`)

**Decisión.** La enumeración pasa a tener tres constructores, uno por desenlace del art. 5.b) sobre una
entrega ya calificada como lucrativa (`ADR 012` §1 y §4):

| Valor | Supuesto | Precepto |
| :--- | :--- | :--- |
| `DoneeOrFavouredParty` | Regla general: el perceptor es persona física y no hay presunción del art. 4.2 | art. 5.b) |
| `MinorDescendantUnderArticle4Two` | Presunción del art. 4.2 no rebatida: el sujeto es el descendiente menor | art. 4.2 |
| `LegalEntityNotSubjectArticle3Two` | El adquirente es persona jurídica: el incremento no está sujeto | art. 3.2 |

El tercero no es una clase de contribuyente y por eso se declara aparte: es la **no sujeción** del art.
3.2, que además desplaza el tributo al Impuesto sobre Sociedades. `obligation_to_pay_tax` no cambia de
fórmula —sigue publicando la condición del art. 5.b)—, de modo que la no sujeción no se confunde con una
obligación incumplida ni con una cuota cero.

**Alternativas descartadas.** (i) `optional of IsdDonationTaxpayerKind` con `Absent`: expresa «no hay
contribuyente» sin decir por qué, y el llamador necesita distinguir la no sujeción del art. 3.2 de un
dato que falta. (ii) Segunda entrada booleana `recipient_is_legal_entity`: duplica el mismo hecho y
permite estados contradictorios (las dos a `true`). (iii) Dejar la enumeración como estaba y documentar
el `false` en un comentario: es exactamente la categoría falsa que el hallazgo H-1 denuncia.

**Precedencia: el art. 3.2 se declara como excepción de la presunción del art. 4.2.** La cadena de
`label`/`exception` es `donatario → presunción del 4.2 → no sujeción del 3.2`, de modo que la no
sujeción prevalece cuando concurre con los hechos de la presunción. Es una **decisión de modelado, no
una lectura literal**: el BOE no ordena los dos preceptos. El razonamiento es que el art. 3.2 excluye
objetivamente el incremento del hecho imponible y la presunción del art. 4 presume un título dentro de
él, así que no puede crear sujeción donde la ley dice que no la hay; y el resultado es preferible a una
`ConflictError` que el modelo no podría resolver ni explicar. Un llamador que afirme a la vez los hechos
del art. 4.2 y una persona jurídica obtiene la no sujeción con la presunción publicada como hecho; el
caso está en los dos ficheros de tests. La condición de la regla es el reverso del hecho del contrato
(`not recipient_is_physical_person`) porque el supuesto del art. 3.2 es precisamente «personas
jurídicas»; no es una negación puesta para silenciar un conflicto (`AGENTS.md` §1.2), y así se razona en
el comentario del módulo.

**Dos límites conocidos, que no se cierran aquí.** (i) El reverso del contrato es más ancho que el art.
3.2: «no persona física» incluye también entes sin personalidad jurídica (comunidad de bienes, herencia
yacente), a los que el precepto no nombra. Se documenta como dato fuera de dominio del llamador; el
contrato no tiene un tercer hecho que los distinga y no se inventa uno. (ii) **La base presumida con
adquirente persona jurídica queda sin frase**: el art. 4.2 cuantifica la presunción «a favor de éstos»,
los descendientes menores, y con un adquirente jurídico el módulo publica igualmente
`Present transferred_assets_and_rights_value`. Ningún consumidor la usa hoy y `obligation_to_pay_tax` es
`false`, así que no mueve una cuota, pero el contrato debe decir si esa base se publica o si se condiciona
al perceptor; hasta entonces, los dos ficheros de tests la dejan **sin aseverar** (hallazgo H-14).

## Parte 2 — `W5-ISD-GA-02`: la proporción del art. 8.Cuatro, párrafo cuarto, entra como fracción

**La pregunta.** El párrafo cuarto del art. 8.Cuatro manda aplicar la reducción «en la misma proporción»
cuando el derecho a la exención del Impuesto sobre el Patrimonio es parcial, y el contrato congelado solo
tenía el booleano `assets_covered_by_wealth_tax_business_exemption`: el módulo aplicaba el 99 % entero.
Afecta al importe, así que no se podía cerrar con la duda abierta (H-2).

**El texto.**

> «En caso de que tan solo se tenga derecho parcial a la exención regulada en el número 8 del artículo 4
> de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio, también será de aplicación, en la
> misma proporción, esta reducción.» (`sources/ccaa/2026/galicia/BOE-A-2011-18161.md:1008`)

**Decisión.** La entrada booleana se sustituye por una fracción:

- `input wealth_tax_business_exemption_fraction content decimal`, con dominio `[0, 1]` en la escala que
  fija `ADR 003` §3.e.2 (fracción, no porcentaje 0–100): `0` es no tener derecho alguno a la exención del
  art. 4.8 de la Ley 19/1991, `1` la exención plena y un valor intermedio el derecho parcial.
- La reducción procede si la fracción es mayor que cero, que es la letra d) del apartado leída con su
  párrafo cuarto: cualquier grado de derecho a la exención abre la reducción.
- Importe: `$1.00 * (99% * fraction * (decimal of donated_business_acquisition_value))`, un solo
  redondeo al céntimo sobre la magnitud compuesta (`ADR 003` §3.c.2 y §3.d); se acota en `$0` porque una
  reducción no es negativa (`ADR 003` §4.1).
- El módulo **no inventa** el dato ni lo presume: ni un valor por defecto, ni un `1` implícito, ni un
  recorte con `Decimal.min`/`Decimal.max`. Una fracción fuera de `[0, 1]` es un dato fuera de dominio del
  llamador (`ADR 003` §4.4): el módulo publica el producto tal cual —`-0,1` no abre la condición del
  art. 8.Cuatro.d) y `1,5` da un importe por encima del 99 %— sin enmascararlo con una acotación que el
  precepto no ordena, y los tests fijan `0`, el punto intermedio y `1` porque fuera del dominio el
  esperado sería un dato inventado.

**Alternativas descartadas.** (i) Un segundo booleano «parcial/total»: no transporta la proporción y
obliga a inventar el porcentaje. (ii) Un `integer` en porcentaje 0–100: rompe la unidad de fracción de
`ADR 003` §3.e.2 para el mismo concepto en el resto del repositorio. (iii) Acotar el booleano a
«exención plena» en la spec y dejar el caso parcial fuera del modelo: el párrafo cuarto es texto del
precepto y afecta al importe, así que modelarlo es lo que evita una reducción mal calculada.

## Parte 3 — `W5-ISD-GA-03`: el umbral «4 años» se retira porque no tiene ancla

**La pregunta.** El fragmento declaraba `4 años` entre los `boundary_thresholds` del ticket y lo anclaba
a «art. 8.Nueve y art. 8.Cinco.d), mantenimiento en el patrimonio del adquirente». La propia anotación
reconocía que el art. 8.Cinco fija cinco años.

**El texto.** Los tres apartados que modela el ticket —8.Cinco, 8.Siete y 8.Nueve— fijan plazos de un
año (`:1076`, cambio de la situación de abandono; `:1082`, incorporación a instrumentos de gestión
conjunta), dos años (`:1028`, actividad de la explotación) y cinco años (`:1026` y `:1078`,
mantenimiento), y el art. 8.Siete se remite al plazo estatutario de permanencia. **Ninguno fija cuatro
años.** Los plazos de cuatro años del capítulo están en el art. 8.Ocho (centro de gestión en `:1062` y
contrato laboral «en este periodo de cuatro años» en `:1064`), que es el ticket `W5-ISD-GA-04`.

**Decisión.** Se retira `4 años` de `boundary_thresholds` y su entrada de `threshold_articles`, con la
razón escrita en `notes`. No se sustituye por otro plazo: el umbral no se sella sin ancla, y la prueba
de los cinco años ya está en el ticket con su precepto. El fichero del Oracle ya lo había advertido por
su cuenta (`src/ccaa/tests/test_galicia_isd_agrarian_and_forest_reductions_oracle.catala_en.md:104`).

## Parte 4 — `W5-ISD-GA-01`: qué afirma y qué no afirma `regional_reductions_available`

**La duda.** El Oracle preguntó si el booleano debe apagarse cuando `reduction_base` es negativa o cuando
el llamador no pide la reducción. La fórmula no cambia; falta la frase del contrato.

**Decisión.** `regional_reductions_available` es la conjunción de los dos hechos del art. 8: que el
contribuyente solicite la reducción (apartado Dos.1, «no se aplicarán de oficio») y que no concurra la
incompatibilidad con las reducciones estatales «establecidas en consideración a la naturaleza del bien»
(apartado Uno). No afirma que se cumplan los requisitos de ninguna reducción concreta —eso lo publica el
scope de cada una— y **no depende del signo de `reduction_base`**: el apartado Dos.2 define la magnitud y
el apartado Uno dice cuándo puede aplicarse, y son dos salidas distintas con su propio precepto. Una base
negativa es un dato fuera de dominio del llamador (`ADR 003` §4.4) y no un motivo para apagar el booleano.

## Consecuencias y pruebas asociadas

1. **Huellas nuevas.** `W5-ISD-02` y `W5-ISD-GA-02` recongelan su `catala-metadata`; el SHA-256 de cada
   texto queda en su `catala_metadata_sha256` y el bloque incrustado en el módulo se reescribe desde el
   fragmento, byte a byte, con el único salto de línea que impone la valla.
2. **Nada más del fragmento cambia:** ni `produces`, ni `consumes`, ni los otros ocho tickets. `W5-ISD-GA-03`
   solo pierde el umbral sin ancla y `W5-ISD-GA-01` solo añade la frase, sin tocar su `catala_metadata`.
3. **Tests.** `W5-ISD-02` añade en los dos ficheros el caso de la persona jurídica con el tercer valor;
   `W5-ISD-GA-02` reescribe la entrada en todos sus casos y añade los de fracción `0`, intermedia y `1`;
   `W5-ISD-GA-04` recibe del Oracle los casos que discriminan el tope y el umbral (H-4).
4. **Ningún módulo se declara `validado_aeat`** por este ADR: sigue faltando el contraste con el Manual
   Práctico o con Renta WEB Open que exige `AGENTS.md` §3, y no se hace ninguna afirmación ante la AEAT.
5. **Aislamiento de roles.** La spec congelada se escribe aquí (Planner); los módulos y sus tests de
   Coder se tocan en la misma rama con el contrato ya cerrado, y los ficheros del Oracle se completan sin
   ver el código del Coder, como manda `AGENTS.md` §5.2.
