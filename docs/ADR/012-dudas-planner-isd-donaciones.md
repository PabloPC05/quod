# ADR-012: Decisiones del Planner de la Oleada 5B (Impuesto sobre Sucesiones y Donaciones, solo donaciones)

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Planner de la Oleada 5B)
- **Ámbito:** `W5-ISD-01` a `W5-ISD-05` (capa estatal) y `W5-ISD-GA-01` a `W5-ISD-GA-06` (capa de
  Galicia), congelados en `docs/wave5_backlog/isd_donaciones.json`
- **Fuentes** (fijadas en `sources/MANIFEST.json` con `scripts/fetch_norm.sh`):
  - Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones (`ISD_29_1987`):
    `sources/isd_29_1987/2026/BOE-A-1987-28141.md`, commit
    `ecc4d995586c21893790b4a1b83594d88cdb9b58`, SHA-256
    `a25403afc576154f946eab21aafb8e82fd8030db477348a05034fa3ef370c2af`.
  - Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las
    Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía
    (`LEY_22_2009_FINANCIACION_CCAA`): `sources/aux/2026/BOE-A-2009-20375.md`, commit
    `52f471acaaa29b4edb7a2f2d197186acfdeebf6e`, SHA-256
    `b9eebc93e7446148ad837859e21d08c3ff0ae638905a14d4d1e72f4940a39edf`.
  - Decreto Legislativo 1/2011, de 28 de julio, texto refundido de las disposiciones legales de la
    Comunidad Autónoma de Galicia en materia de tributos cedidos por el Estado (`CCAA_GALICIA`):
    `sources/ccaa/2026/galicia/BOE-A-2011-18161.md`, commit
    `0cf377100bb14930bea220ecc7128940ffb15f5a`, SHA-256
    `d2a2c3753bc64c70008ab255b94021e42ac40ed934efca47a6aaf03e4c9504c3`.
  - Código Civil (`CODIGO_CIVIL`): `sources/aux/2026/BOE-A-1889-4763.md`, commit
    `c95157bae0d7f24a9b5ade37aa6682854793658a`, SHA-256
    `f205e308bd139aa770e5b3c40df2fe806f15af825e41650fbe2434c68987a660`.
  - Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas
    (`LIRPF_35_2006`): `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, commit
    `688dc2066620c95c604b1d2673bcc8e1b8c5386b`, SHA-256
    `37c43499c50d45cb82a18330281d91de82840cc4073a2faac854fadf1db07347`.
  - `docs/ADR/003-convenciones-de-modelado.md` (desigualdades, plazos, `money` frente a `decimal` y
    redondeo único) y `docs/ADR/002-umbrales-de-edad.md`.
- **Origen:** dudas del Planner al leer las tres normas fijadas, resueltas antes de congelar la
  `catala-metadata`. Los cierres `docs/ticket_reports/W5-*-__planner.json` citan estos apartados en
  `decisions` y no dejan ninguna duda con `needs_adr: true` ni de severidad `alta`.

## Contexto

La Ley 29/1987 es de 1987 y su texto vigente conserva tres clases de problemas que la Oleada 1 y la
Oleada 2 no habían encontrado juntas:

1. **Remisiones a normas derogadas.** Los arts. 20.1, 21.1 y 22.1 remiten a la Ley 21/2001, de 27 de
   diciembre, que ya no está en vigor: la competencia normativa sobre el ISD la regula hoy el art. 48
   de la Ley 22/2009. Copiar el texto es obligatorio (`AGENTS.md` §1.1); modelar la remisión muerta,
   no.
2. **Calificación civil antes que cuantificación tributaria.** El ISD grava «La adquisición de bienes
   y derechos por donación o cualquier otro negocio jurídico a título gratuito» y no define qué es una
   donación: eso está en los arts. 618 y 619 del Código Civil, y el art. 619 contiene la frontera
   exacta con la retribución de servicios, que es renta del perceptor en el IRPF.
3. **Competencia autonómica sobre la base liquidable.** Las Comunidades Autónomas pueden crear,
   mantener o mejorar las reducciones, y el art. 48.1.a) de la Ley 22/2009 distingue tres supuestos
   con consecuencias distintas: reducción propia (se suma después de la estatal), mejora de una
   estatal (la sustituye) y reducción estatal (se aplica siempre).

El Planner trabaja solo con donaciones: no modela `mortis causa`, ni el Impuesto sobre Transmisiones
Patrimoniales y Actos Jurídicos Documentados, ni los seguros sobre la vida.

## Decisiones

### 1. Calificación: cuándo una entrega por servicios es donación y cuándo es deuda exigible

**Ambigüedad.** El art. 3.1.b) del ISD grava la donación sin definirla, y los servicios prestados al
donante pueden ser (a) liberalidad, (b) donación remuneratoria y (c) contraprestación de una deuda
exigible. Las tres llegan al mismo contribuyente y producen consecuencias tributarias opuestas.

**Texto fijado, byte a byte.** Código Civil:

> `sources/aux/2026/BOE-A-1889-4763.md:6538` — «La donación es un acto de liberalidad por el cual una
> persona dispone gratuitamente de una cosa en favor de otra, que la acepta.»

> `sources/aux/2026/BOE-A-1889-4763.md:6542` — «Es también donación la que se hace a una persona por
> sus méritos o por los servicios prestados al donante, siempre que no constituyan deudas exigibles, o
> aquella en que se impone al donatario un gravamen inferior al valor de lo donado.»

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:126` — «b) La adquisición de bienes y derechos por
> donación o cualquier otro negocio jurídico a título gratuito, «intervivos».»

**Decisión.** La calificación se formaliza en el *scope* `IsdTransferClassification` del módulo
`Isd_transfer_and_taxable_event` (`W5-ISD-01`), con una enumeración de cinco naturalezas y entradas
booleanas que son hechos del llamador:

| Entrada booleana (hecho del llamador) | Precepto |
| :--- | :--- |
| `liberality_proven` | art. 618 CC, «acto de liberalidad» |
| `donee_acceptance_proven` | art. 618 CC, «en favor de otra, que la acepta» |
| `merit_or_service_rendered_to_donor` | art. 619 CC, primera parte |
| `service_constitutes_payable_debt` | art. 619 CC, «siempre que no constituyan deudas exigibles» |
| `donee_bears_charge_below_value` | art. 619 CC, segunda parte |
| `onerous_consideration_paid` | art. 3.1.b) ISD, «a título gratuito» |
| `title_is_succession_or_life_insurance` | arts. 3.1.a) y 3.1.c) ISD |

| Hecho | `transfer_nature` | Sujeción al ISD | IRPF |
| :--- | :--- | :--- | :--- |
| Liberalidad con disposición gratuita y aceptación | `LucrativeInterVivos` | Sí (art. 3.1.b) | Renta del perceptor no sujeta (art. 6.4); ganancia del donante (arts. 33 y 36) |
| Méritos o servicios **no** exigibles | `RemuneratoryInterVivos` | Sí (art. 3.1.b) | Idem |
| Méritos o servicios que **sí** son deuda exigible | `PayableServicePayment` | No | Rendimiento del perceptor sujeto al IRPF; el donante no tiene ganancia |
| Contraprestación onerosa | `OnerousTransmission` | No (ITP y AJD o IVA, fuera de la oleada) | No |
| Herencia, legado, seguro sobre la vida | `SuccessionOrLifeInsurance` | Sí, por los arts. 3.1.a) y 3.1.c), fuera de la Oleada 5B | Renta no sujeta (art. 6.4) |

Tres precisiones que la `catala-metadata` congela:

1. **«siempre que no constituyan deudas exigibles» es una condición del texto, no una negación
   artificial.** Se modela con la entrada positiva `service_constitutes_payable_debt` y el predicado
   del art. 619 se aplica sobre ella dentro del *scope*; la `catala-metadata` no declara ninguna
   condición negativa disfrazada, que es lo que prohíbe `AGENTS.md` §1.2.
2. **El gravamen del art. 619 no excluye la donación.** El texto dice que también es donación la que
   impone un gravamen inferior al valor de lo donado: la naturaleza es lucrativa y el gravamen minora
   la base por los arts. 9.1.b) y 16 (§5).
3. **`SuccessionOrLifeInsurance` se declara aunque no se modele.** Sin esa rama, el *scope* devolvería
   «donación» por omisión ante una herencia, que es el defecto que la enumeración existe para evitar.

**Por qué el hecho y no el cálculo.** La liberalidad, la aceptación y el carácter exigible de la deuda
son pruebas, no operaciones aritméticas: entran como `input` con su cita, conforme a `ADR 003` §4.2
(«Nada que no esté en `sources/` se modela: entra como `input`») y §4.4 (las precondiciones son del
llamador).

### 2. Encadenamiento con la renta del perceptor y con la ganancia del donante

**Ambigüedad.** La misma entrega puede quedar gravada dos veces —ISD del que recibe y renta del mismo
que recibe, o ISD más ganancia del que da— si no se fija cuál es la frontera. La ley la fija en dos
sitios distintos y ninguno de los dos está en el ISD.

**Texto fijado, byte a byte.**

> `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:294` — «4\. No estará sujeta a este impuesto la
> renta que se encuentre sujeta al Impuesto sobre Sucesiones y Donaciones.»

> `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:1404` — «1\. Son ganancias y pérdidas
> patrimoniales las variaciones en el valor del patrimonio del contribuyente que se pongan de
> manifiesto con ocasión de cualquier alteración en la composición de aquél, salvo que por esta Ley se
> califiquen como rendimientos.»

> `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:1498` — «a) En el supuesto de transmisión onerosa o
> lucrativa, la diferencia entre los valores de adquisición y transmisión de los elementos
> patrimoniales.»

> `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:1522` — «Cuando la adquisición o la transmisión
> hubiera sido a título lucrativo se aplicarán las reglas del artículo anterior, tomando por importe
> real de los valores respectivos aquéllos que resulten de la aplicación de las normas del Impuesto
> sobre Sucesiones y Donaciones, sin que puedan exceder del valor de mercado.»

> `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:1432` — «c) Con ocasión de las transmisiones
> lucrativas de empresas o participaciones a las que se refiere el apartado 6 del artículo 20 de la Ley
> 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.»

**Decisión.** `IsdTransferClassification` publica las dos consecuencias como salidas propias, de modo
que el encadenado no se haga por olfato en un módulo posterior:

1. `donee_income_subject_to_personal_income_tax` es **la negación exacta** de la sujeción al ISD. El
   art. 6.4 LIRPF no dice que la donación no sea renta: dice que no está sujeta la renta **que se
   encuentre sujeta** al ISD. Por tanto, una entrega que no es donación —el pago de una deuda
   exigible— no puede ampararse en esa exclusión y es rendimiento del perceptor en el IRPF. Es la
   consecuencia que hace que el art. 619 no sea una etiqueta civil sin efecto fiscal.
2. `donor_capital_gain_subject_to_personal_income_tax` es `true` en las dos naturalezas lucrativas,
   salvo cuando la donación es la del art. 20.6 del ISD, por el art. 33.3.c) LIRPF. Ese hecho lo
   publica el ticket `W5-ISD-04` (`IsdFamilyBusinessDonationReduction.family_business_reduction_applies`)
   y entra en la calificación como `assets_covered_by_article_20_6`, para no duplicar en dos módulos la
   comprobación de las condiciones del art. 20.6.

**No hay doble gravamen de la misma operación** porque las dos sujeciones recaen sobre magnitudes
distintas: el ISD grava el incremento patrimonial del donatario y la ganancia del art. 36 grava la
variación patrimonial del donante, valorada con las reglas del ISD (art. 36, párrafo primero: «tomando
por importe real de los valores respectivos aquéllos que resulten de la aplicación de las normas del
Impuesto sobre Sucesiones y Donaciones, sin que puedan exceder del valor de mercado»). El art. 6.4
LIRPF cierra el círculo por el otro lado: la renta del **perceptor** de la donación no tributa, porque
tributa en el ISD. La frontera es simétrica y no admite las dos cosas a la vez para el mismo sujeto y
la misma magnitud.

**Comprobación de los cuatro casos** (son los que el Oracle debe probar en `W5-ISD-01`):

| Caso | ISD del donatario | IRPF del perceptor | IRPF del donante |
| :--- | :--- | :--- | :--- |
| Donación de 20.000 € en metálico | Sí | No (art. 6.4) | Sí (arts. 33.1, 34.1.a) y 36) |
| Donación de empresa del art. 20.6 | Sí, con la reducción del 95 % | No | No (art. 33.3.c) |
| Pago de 20.000 € por servicios con deuda exigible | No | Sí, como rendimiento | No |
| Méritos o servicios no exigibles (art. 619) | Sí | No | Sí |

### 3. El título gratuito y las personas jurídicas (art. 3.1.b y 3.2)

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:130` — «2\. Los incrementos de patrimonio a que se
> refiere el número anterior, obtenidos por personas jurídicas, no están sujetos a este impuesto y se
> someterán al Impuesto sobre Sociedades.»

**Decisión.** El hecho imponible vive en un *scope* propio, `IsdDonationTaxableEvent`, que recibe la
naturaleza ya calificada y la naturaleza jurídica del adquirente. La separación es deliberada: la
calificación es civil y el hecho imponible es tributario, y mezclarlas obligaría a la calificación a
conocer el Impuesto sobre Sociedades. Con `recipient_is_legal_person = true` el *scope* devuelve
`subject_to_corporate_income_tax = true` y `subject_to_inheritance_and_gift_tax = false`.

### 4. Sujeto pasivo y presunciones (arts. 4 y 5)

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:152` — «b) En las donaciones y demás transmisiones
> lucrativas «inter vivos» equiparables, el donatario o el favorecido por ellas.»

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:136` — «1\. Se presumirá la existencia de una
> transmisión lucrativa cuando de los registros fiscales o de los datos que obren en la Administración
> resultare la disminución del patrimonio de una persona y simultáneamente o con posterioridad, pero
> siempre dentro del plazo de prescripción del artículo 25, el incremento patrimonial correspondiente en
> el cónyuge, descendientes, herederos o legatarios.»

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:138` — «2\. En las adquisiciones a título oneroso
> realizadas por los ascendientes como representantes de los descendientes menores de edad, se presumirá
> la existencia de una transmisión lucrativa a favor de éstos por el valor de los bienes o derechos
> transmitidos, a menos que se pruebe la previa existencia de bienes o medios suficientes del menor para
> realizarla y su aplicación a este fin.»

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:140` — «3\. Las presunciones a que se refieren los
> números anteriores se pondrán en conocimiento de los interesados para que puedan formular cuantas
> alegaciones y pruebas estimen convenientes a su derecho, antes de girar las liquidaciones
> correspondientes.»

**Decisiones.**

1. **La presunción es una salida, no una condición del hecho imponible.** El art. 4.1 presume el
   *título* lucrativo, no el sujeto pasivo: el contribuyente sigue siendo el del art. 5.b). El *scope*
   `IsdDonationTaxpayer` publica `presumption_of_lucrative_transmission`,
   `presumed_taxable_base` (el «valor de los bienes o derechos transmitidos» del art. 4.2) y
   `taxpayer_kind` con dos valores: `DoneeOrFavouredParty` y `MinorDescendantUnderArticle4Two`.
2. **El importe presumido es `optional of money`.** Cuando no se cumple ninguna presunción el *scope*
   devuelve `Absent` y no `$0`, porque un cero afirmaría que la presunción existe con base nula
   (`ADR 003` §3.e.4).
3. **La prueba del menor es un hecho del llamador** (`minor_had_sufficient_prior_means_and_applied_them`):
   el art. 4.2 no fija un importe comparable, exige probar «la previa existencia de bienes o medios
   suficientes del menor para realizarla y su aplicación a este fin».
4. **El art. 4.3 no entra en el cálculo.** Publica `presumption_duly_communicated` para que el llamador
   pueda rechazar una liquidación girada sin oír al interesado, pero no condiciona la cuota: es un
   trámite, no un supuesto del tributo.
5. **El plazo del art. 25 no se computa.** Se remite a los «artículos 64 y siguientes de la Ley
   General Tributaria», que no está fijada en `sources/`: el hecho entra ya valorado
   (`related_party_wealth_increase_within_prescription`).

   > **Nota (2026-12-15, ADR 042 §1.4).** La premisa de la frase anterior ya no se sostiene: la Ley
   > 58/2003 está fijada en `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`. Lo que se mantiene es la
   > conclusión —el cómputo del plazo no se practica en `W5-ISD-02`—, pero por la razón correcta: el
   > plazo exige la fecha de la disminución, la del incremento y sus interrupciones, que la interfaz
   > congelada no lleva, y su cómputo pertenece a la capa LGT (Oleada 6).

### 5. Base imponible: valor, cargas y deudas (arts. 9, 16 y 17)

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:198` — «b) En las donaciones y demás transmisiones
> lucrativas ''inter vivos'' equiparables, el valor neto de los bienes y derechos adquiridos,
> entendiéndose como tal el valor de los bienes y derechos minorado por las cargas y deudas que fueren
> deducibles.»

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:202` — «2\. A efectos de este impuesto, salvo que
> resulte de aplicación alguna de las reglas contenidas en los siguientes apartados de este artículo o
> en los artículos siguientes, se considerará valor de los bienes y derechos su valor de mercado. No
> obstante, si el valor declarado por los interesados es superior al valor de mercado, esa magnitud se
> tomará como base imponible.»

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:210` — «Cuando no exista valor de referencia o este no
> pueda ser certificado por la Dirección General del Catastro, la base imponible, sin perjuicio de la
> comprobación administrativa, será la mayor de las siguientes magnitudes: el valor declarado por los
> interesados o el valor de mercado.»

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:286` — «En las donaciones y demás transmisiones
> lucrativas "inter vivos" equiparables, del valor de los bienes y derechos adquiridos se deducirán las
> cargas que reúnan los requisitos establecidos en el artículo 12 de esta Ley.»

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:292` — «Del valor de los bienes donados o adquiridos
> por otro título lucrativo «inter vivos» equiparable, sólo serán deducibles las deudas que estuviesen
> garantizadas con derechos reales que recaigan sobre los mismos bienes transmitidos, en el caso de que
> el adquirente haya asumido fehacientemente la obligación de pagar la deuda garantizada.»

**Decisiones.**

1. **El valor de mercado, el valor declarado y el valor de referencia son datos del llamador.** El
   texto del ISD no contiene reglas de valoración propias para la donación más allá de la remisión al
   mercado y al catastro; el valor de mercado se define en el art. 9.2, párrafo segundo («el precio más
   probable por el cual podría venderse, entre partes independientes, un bien libre de cargas») y el
   valor de referencia lo certifica la Dirección General del Catastro. Ambos entran como `input`
   (`market_value`, `declared_value`, `cadastral_reference_value`).
2. **Las tres ramas del art. 9.3 se modelan.** Valor de referencia; valor declarado si es superior; y,
   sin valor de referencia certificable, **la mayor** de valor declarado o de mercado —con `Money.max`,
   porque el texto dice «la mayor de las siguientes magnitudes» y no una condición alternativa.
3. **La remisión del art. 16 al art. 12 se lee como remisión al requisito de la carga.** El art. 12
   (`sources/isd_29_1987/2026/BOE-A-1987-28141.md:258`) dice: «Del valor de los bienes, únicamente
   serán deducibles las cargas o gravámenes de naturaleza perpetua, temporal o redimibles que aparezcan
   directamente establecidos sobre los mismos y disminuyan realmente su capital o valor, como los censos
   y las pensiones, sin que merezcan tal consideración las cargas que constituyan obligación personal del
   adquirente ni las que, como las hipotecas y las prendas, no suponen disminución del valor de lo
   transmitido, sin perjuicio, en su caso, de que las deudas que garanticen puedan ser deducidas si
   concurren los requisitos establecidos en el artículo siguiente.» Está
   redactado para las adquisiciones «mortis causa» y el art. 16, situado en la sección de las
   transmisiones lucrativas «inter vivos», lo cita solo por los «requisitos». El Planner congela la
   lectura de que lo remitido es **el requisito de la carga** —que disminuya el valor del bien— y no la
   enumeración de los arts. 12 a 14: la acreditación de ese requisito es un hecho del llamador
   (`charges_meet_article_12_requirements`). Alternativa descartada: modelar el art. 12 entero, que
   mezclaría gastos de última enfermedad y de sepelio, propios de la sucesión.
4. **Las deudas del art. 17 sí se calculan.** El precepto exige dos condiciones acumulativas (garantía
   con derecho real sobre los mismos bienes y asunción fehaciente) y el *scope*
   `IsdDonationDeductibleAmounts` las aplica. Si el adquirente no asume la deuda, el párrafo segundo del
   art. 17 le da «derecho del adquirente a la devolución de la porción de la cuota tributaria correspondiente a
dicho importe»: la porción exige la cuota, que aún no existe en este punto de la cadena, así que el *scope*
   publica `non_deductible_debt_amount` y no inventa la devolución.
5. **El art. 29 del ISD queda citado y fuera del alcance mínimo, con su razón.** El art. 29 manda
   tributar «por su total importe» a las donaciones con causa onerosa y a las remuneratorias y
   «solamente por la diferencia» si hay prestaciones recíprocas o un gravamen. Una vez que el gravamen
   del art. 619 CC entra como carga deducible del art. 16, la base del art. 9.1.b) coincide con «la
   diferencia» del art. 29; y el valor de los servicios prestados al donante no es una carga sobre los
   bienes adquiridos, de modo que el «total importe» del art. 29 y el «valor neto» del art. 9.1.b)
   coinciden también. El fragmento modela el art. 9.1.b) y deja el art. 29 en `out_of_scope` con esta
   explicación, para no duplicar la misma regla en dos módulos.
6. **La base imponible no se acota a `$0`.** El art. 9.1.b) ordena una minoración y no dice que el
   resultado no pueda ser negativo; acotar donde la ley no lo manda oculta que las cargas superan el
   valor (`ADR 003` §4.1). Un resultado negativo es un error del llamador (`ADR 003` §4.4).

### 6. Competencia autonómica sobre las reducciones: la remisión muerta a la Ley 21/2001

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:328` — «1\. En las adquisiciones gravadas por este
> impuesto, la base liquidable se obtendrá aplicando en la base imponible las reducciones que, conforme
> a lo previsto en la Ley 21/2001, de 27 de diciembre, por la que se regulan las medidas fiscales y
> administrativas del nuevo sistema de financiación de las Comunidades Autónomas de régimen común y
> Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma. Estas reducciones
> se practicarán por el siguiente orden: en primer lugar, las del Estado y, a continuación, las de las
> Comunidades Autónomas.»

> `sources/aux/2026/BOE-A-2009-20375.md:1284` — «Asimismo, las Comunidades Autónomas podrán regular
> las establecidas por la normativa del Estado, manteniéndolas en condiciones análogas a las
> establecidas por éste o mejorándolas mediante el aumento del importe o del porcentaje de reducción, la
> ampliación de las personas que puedan acogerse a la misma o la disminución de los requisitos para
> poder aplicarla.»

> `sources/aux/2026/BOE-A-2009-20375.md:1286` — «Cuando las Comunidades Autónomas creen sus propias
> reducciones, éstas se aplicarán con posterioridad a las establecidas por la normativa del Estado. Si la
> actividad de la Comunidad Autónoma consistiese en mejorar una reducción estatal, la reducción mejorada
> sustituirá, en esa Comunidad Autónoma, a la reducción estatal. A estos efectos, las Comunidades
> Autónomas, al tiempo de regular las reducciones aplicables deberán especificar si la reducción es
> propia o consiste en una mejora de la del Estado.»

> `sources/aux/2026/BOE-A-2009-20375.md:1294` — «Las deducciones y bonificaciones aprobadas por las
> Comunidades Autónomas resultarán, en todo caso, compatibles con las deducciones y bonificaciones
> establecidas en la normativa estatal reguladora del impuesto y no podrán suponer una modificación de
> las mismas. Estas deducciones y bonificaciones autonómicas se aplicarán con posterioridad a las
> reguladas por la normativa del Estado.»

**Decisiones.**

1. **Se cita la Ley 22/2009, no la Ley 21/2001.** El texto del ISD se transcribe literalmente en el
   módulo (con su remisión a la Ley 21/2001), pero la regla que se modela es la vigente: el art. 48 de
   la Ley 22/2009. No es una enmienda del BOE: es la única lectura que no aplica una ley derogada.
2. **La reducción se modela como una estructura, no como un importe.** El art. 48.1.a) distingue tres
   supuestos y obliga a la Comunidad a decir cuál es el suyo; una lista de importes no puede expresar la
   sustitución. Por eso el fragmento congela:

   ```
   declaration enumeration IsdReductionOrigin:
     -- State
     -- RegionalOwn
     -- RegionalImprovementOfStateReduction

   declaration structure IsdDonationReduction:
     data reduction_amount content money
     data reduction_origin content IsdReductionOrigin
     data replaced_state_reduction_amount content optional of money
   ```

3. **Orden de aplicación y sustitución.** El *scope* `IsdDonationTaxableBaseReductions` aplica primero
   las estatales (`state_reductions_applied = Σ estatales − Σ importes sustituidos`) y después las
   autonómicas, y acota la base liquidable en `$0` con `Money.max`, porque el art. 20 no permite que
   resulte negativa.
4. **La composición de las dos listas es del llamador.** El art. 48.1.a) no agrega las reducciones en
   ningún *scope* del texto: cada módulo publica la suya y el integrador compone la lista. Los
   `consumes` lo declaran con `from: null` y `status: "pending"`, para que el hueco sea visible en
   `check_contracts.py` en vez de quedar implícito.
5. **Art. 20.5: la donación sin reducciones autonómicas.** Si la Comunidad no ha regulado reducciones o
   su normativa no resulta aplicable, «la base liquidable coincidirá, en todo caso, con la imponible,
   salvo lo dispuesto en los siguientes apartados y en la disposición final primera»
   (`sources/…/BOE-A-1987-28141.md:364`): las reducciones de los apartados 6 y 7 se aplican igualmente,
   y la salvedad de la disposición final primera (desmembraciones y usufructo) queda fuera del alcance
   mínimo.

### 7. Reducciones estatales de la donación y la exención del Impuesto sobre el Patrimonio

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:366` — «6\. En los casos de transmisión de
> participaciones "ínter vivos", en favor del cónyuge, descendientes o adoptados, de una empresa
> individual, un negocio profesional o de participaciones en entidades del donante a los que sea de
> aplicación la exención regulada en el apartado octavo del artículo 4 de la Ley 19/1991, de 6 de junio,
> del Impuesto sobre el Patrimonio, se aplicará una reducción en la base imponible para determinar la
> liquidable del 95 por 100 del valor de adquisición, siempre que concurran las condiciones siguientes:»

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:382` — «7\. La misma reducción en la base imponible
> regulada en el apartado anterior y con las condiciones señaladas en sus letras a) y c) se aplicará, en
> caso de donación, a favor del cónyuge, descendientes o adoptados, de los bienes comprendidos en los
> apartados uno, dos y tres del artículo 4 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el
> Patrimonio, en cuanto integrantes del Patrimonio Histórico Español o del Patrimonio Histórico o
> Cultural de las Comunidades Autónomas.»

**Decisiones.**

1. **El 95 % es un producto único** sobre el valor de adquisición, con un solo redondeo al céntimo
   (`ADR 003` §3.c.2 y §3.d).
2. **Las condiciones a), b) y c) son hechos del llamador, salvo la edad.** La edad del donante
   («sesenta y cinco o más años») se modela como `donor_completed_age >= 65` sobre un entero ya
   calculado con `Fiscal_types.CompletedAge` a la fecha de la donación (`ADR 002` y `ADR 003` §1.3).
   Las demás —discapacidad permanente absoluta o gran invalidez, cese en las funciones de dirección,
   mantenimiento de lo adquirido y del derecho a la exención durante diez años— son acreditaciones.
3. **La exención del art. 4.8 de la Ley 19/1991 no está fijada en `sources/`.** Entra como booleano
   (`assets_covered_by_wealth_tax_business_exemption`, `assets_covered_by_historical_heritage_protection`)
   y se anota como deuda de fuentes de la oleada (§10).
4. **El art. 20.7 no tiene límite cuantitativo** y se apoya en las letras a) y c) del apartado 6: el
   módulo recibe los mismos hechos que aquel y publica su propia reducción, sin sumarlas.

### 8. Tarifa y coeficientes: una sola enumeración de grupos de parentesco

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:428` — «1\. La cuota íntegra del impuesto se obtendrá
> aplicando a la base liquidable, calculada según lo dispuesto en el artículo anterior, la escala que,
> conforme a lo previsto en la Ley 21/2001, de 27 de diciembre, por la que se regulan las medidas
> fiscales y administrativas del nuevo sistema de financiación de las Comunidades Autónomas de régimen
> común y Ciudades con Estatuto de Autonomía, haya sido aprobada por la Comunidad Autónoma.»

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:488` — «1\. La cuota tributaria por este impuesto se
> obtendrá aplicando a la cuota íntegra el coeficiente multiplicador en función de la cuantía de los
> tramos del patrimonio preexistente que, conforme a lo previsto en la Ley 21/2001, de 27 de diciembre,
> por la que se regulan las medidas fiscales y administrativas del nuevo sistema de financiación de las
> Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por
> la Comunidad Autónoma y del grupo, según el grado de parentesco, señalado en el artículo 20.»

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:501` — «Cuando la diferencia entre la cuota tributaria
> obtenida por la aplicación del coeficiente multiplicador que corresponda y la que resultaría de aplicar
> a la misma cuota íntegra el coeficiente multiplicador inmediato inferior sea mayor que la que exista
> entre el importe del patrimonio preexistente tenido en cuenta para la liquidación y el importe máximo
> del tramo de patrimonio preexistente que motivaría la aplicación del citado coeficiente multiplicador
> inferior, aquélla se reducirá en el importe del exceso.»

**Decisiones.**

1. **La escala del art. 21.2 se declara como `list of Fiscal_math.ScaleBracket`** y se aplica con
   `Fiscal_math.ProgressiveScale`; no se declara ningún tipo de escala propio y no se guarda la columna
   «Cuota íntegra», que es redundante y se contrasta límite a límite en los tests (`ADR 003` §1.2). El
   límite de cada tramo pertenece al tramo inferior.
2. **La regla del exceso del art. 22.2 se modela entera**, porque es aritmética pura y el texto la
   impone: `excess_reduction = max(0; (cuota × coeficiente − cuota × coeficiente inferior) −
   (patrimonio preexistente − máximo del tramo del coeficiente inferior))`. En el primer tramo no hay
   coeficiente inferior y la reducción es `$0`; el Planner lo deja escrito en la nota del ticket para que
   el Coder no invente una rama.
3. **Una sola enumeración de grupos.** `IsdRelationshipGroup` (I a IV) se declara en
   `Isd_state_tariff_and_tax` y la capa de Galicia la importa con `> Using Isd_state_tariff_and_tax`.
   Los grupos del art. 6.dos gallego son **los mismos cuatro** que los del art. 20.2 del ISD —solo
   cambian las cuantías de la reducción, que en la donación no se aplican—, y declarar dos
   enumeraciones equivalentes rompería `AGENTS.md` §1.3. El encuadramiento en un grupo es un hecho de
   parentesco: entra como `input` y el *scope* no lo deduce.
4. **El patrimonio preexistente es un dato del llamador.** El art. 22.3.a) remite a «las reglas del
   Impuesto sobre el Patrimonio» y sus letras b) y c) contienen reglas de exclusión e inclusión que el
   llamador aplica al construir el importe; el módulo no reconstruye el Impuesto sobre el Patrimonio.
5. **Art. 21.3: la tarifa estatal también rige en la donación de inmuebles en el extranjero y para no
   residentes**, con independencia de la escala autonómica. Se modela con tres booleanos
   (`real_obligation_to_contribute`, `real_estate_located_abroad`, `taxpayer_or_donor_not_resident`).

### 9. Capa de Galicia: art. 8 (reducciones), art. 9 (tarifa) y art. 10 (coeficiente)

> `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:964` — «Las reducciones contempladas en este artículo
> son propias de la comunidad autónoma, siendo incompatibles, para una misma adquisición, entre sí y con
> la aplicación de las reducciones reguladas en la Ley 29/1987, de 18 de diciembre, del impuesto sobre
> sucesiones y donaciones, o con las consideradas en leyes especiales en relación con este impuesto
> siempre que hubiesen sido establecidas en consideración a la naturaleza del bien objeto de aquellas.»

> `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:970` — «2\. El porcentaje de reducción se aplicará
> sobre el resultado de deducir del valor del bien o derecho el importe de las cargas y gravámenes que
> contempla el artículo 12 de la Ley 29/1987, de 18 de diciembre, así como la parte proporcional del
> importe de las deudas que sean deducibles de acuerdo con el artículo 17 de la misma ley, siempre que
> estos últimos se hubieran tenido en cuenta en la fijación de la base imponible individual del
> causahabiente.»

> `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:980` — «b) El importe de la donación no podrá
> sobrepasar los 60.000 euros. Este límite es único y se aplica tanto en el caso de una sola donación
> como en el caso de donaciones sucesivas, siempre que se otorgasen a favor de la misma persona
> donataria, provengan de uno o de distintos ascendientes. En caso de que el importe de la donación o
> donaciones a que se refiere este artículo sobrepasase esta cantidad, no habrá derecho a reducción
> alguna.»

> `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:986` — «e) La persona donataria deberá adquirir una
> vivienda ubicada en Galicia en los seis meses siguientes a la donación. En caso de haber varias
> donaciones, el plazo se computará desde la fecha de la primera donación. La reducción no se aplicará a
> donaciones de dinero posteriores a la compra de la vivienda, salvo en los supuestos de adquisición con
> precio aplazado o financiación ajena, siempre que se acreditase que el importe del dinero donado se
> destina al pago del precio pendiente o a la cancelación total o parcial del crédito, con el plazo,
> límites y requisitos establecidos en los apartados anteriores, salvo en la forma de computar el plazo
> de seis meses, que se hará para cada donación.»

> `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:1148` — «b) En el caso de los hechos imponibles
> recogidos en el párrafo b) del artículo 3.1 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre
> sucesiones y donaciones, y siempre que los sujetos pasivos estén incluidos en los grupos I y II del
> artículo 6.dos de este texto refundido y la donación se formalice en escritura pública, se aplicará la
> siguiente tarifa:»

> `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:1156` — «En el caso de no se cumplieran los requisitos
> establecidos en esta letra, será de aplicación la tarifa señalada en la letra anterior.»

> `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:1184` — «La cuota tributaria por el impuesto sobre
> sucesiones y donaciones se obtendrá aplicando a la cuota íntegra el coeficiente multiplicador que
> corresponda de los que se indican a continuación, establecidos en función del patrimonio preexistente
> del contribuyente y del grupo, según el grado de parentesco señalado en el artículo 6.dos del presente
> texto refundido:»

> `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:1196` — «En las adquisiciones mortis causa por sujetos
> pasivos incluidos en el Grupo I del artículo 6.Dos del presente texto refundido, incluidas las
> cantidades percibidas por las personas beneficiarias de seguros sobre la vida, se practicará una
> deducción del 99 % del importe de la cuota.»

**Decisiones.**

1. **Siete apartados del art. 8 se reparten en cuatro tickets** por bloques homogéneos: reglas comunes
   (`Uno` y `Dos`, `W5-ISD-GA-01`), vivienda habitual y empresa familiar (`Tres` y `Cuatro`, `-GA-02`),
   agraria, forestal y rústica (`Cinco`, `Siete` y `Nueve`, `-GA-03`) y nueva empresa e incendios
   (`Ocho` y `Diez`, `-GA-04`). Se descartan de forma expresa el apartado `Seis` (pactos sucesorios,
   adquisiciones del art. 3.1.a) y el art. 12 (donaciones en contratos de vitalicio, que presupone el
   ITP y AJD).
2. **La base de la reducción es la del art. 8.Dos.2** (valor menos cargas y gravámenes del art. 12 y la
   parte proporcional de las deudas del art. 17, «siempre que estos últimos se hubieran tenido en cuenta
   en la fijación de la base imponible individual del causahabiente»). El prorrateo de las deudas no
   tiene clave en el texto: entra como importe del llamador (`proportional_deductible_debts_amount`) y
   no se inventa una regla de reparto (`ADR 003` §4.2).
3. **La incompatibilidad del art. 8.Uno se modela en dos piezas.** Con las reducciones **estatales**,
   solo cuando estén «establecidas en consideración a la naturaleza del bien» —es el caso del art. 20.6
   del ISD y del art. 8.Cuatro gallego—, y por eso el hecho entra como booleano
   (`state_reduction_based_on_asset_nature`). Entre las reducciones **gallegas**, el texto no fija
   prelación: cada *scope* publica la suya y la elección es del contribuyente, que queda declarada en
   `incompatibilities` del fragmento.
4. **El límite de 60.000 euros del art. 8.Tres.b) es una exclusión, no un tope proporcional.** El texto
   dice «no habrá derecho a reducción alguna» si la suma de las donaciones a la misma donataria lo
   supera; el *scope* recibe la suma de las anteriores (`previous_donations_to_same_donee_amount`) y
   anula la reducción, sin prorratear.
5. **El plazo de seis meses se computa con `Date.add_round_down`** desde la fecha de la primera donación,
   con la ventana «inicio excluido, final incluido» de `ADR 003` §2.1 y §2.2, y la rama de las donaciones
   posteriores a la compra se resuelve con el hecho del llamador
   (`donation_paid_pending_price_or_third_party_financing`). La edad de la donataria («menor de 35 años»)
   entra ya calculada y se compara con `completed_age < 35` (`ADR 002`).
6. **El art. 9 tiene tres escalas y la donación usa dos.** La letra b) (5 %, 7 % y 9 %, tres tramos) para
   los grupos I y II con escritura pública, la letra c) para los grupos III y IV (la misma tabla del
   art. 21.2 del ISD) y la letra a) solo por la regla final de la letra b) —«En el caso de no se
   cumplieran los requisitos establecidos en esta letra, será de aplicación la tarifa señalada en la
   letra anterior»—. El *scope* `GaliciaIsdTariff` publica `applicable_scale` y `gross_tax`.
7. **El céntimo del tramo sexto de la letra c) se transcribe literalmente.** La amplitud publicada es
   `7.987,46` euros frente a `7.987,45` del resto de la tabla y del art. 21.2 del ISD
   (`sources/ccaa/2026/galicia/BOE-A-2011-18161.md:1168`). Con esa cifra la tabla gallega cierra al
   céntimo: `7.987,46 × 11,90 % = 950,50774 → 950,51`, `3.734,59 + 950,51 = 4.685,10`, que es la cuota
   publicada en la fila, y `39.943,26 + 7.987,46 = 47.930,72`, que es el límite de la siguiente. El
   céntimo que no encadena está en la tabla del art. 21.2 del ISD, donde `39.943,26 + 7.987,45 =
   47.930,71` frente al límite publicado `47.930,72` (`sources/isd_29_1987/2026/BOE-A-1987-28141.md:443-444`),
   y tampoco mueve la cuota, que en esa fila es también `4.685,10`.
   **Decisión: se copia el BOE y no se corrige** (`AGENTS.md` §1.1), el
   Oracle debe probar la frontera con la cifra publicada y la duda queda registrada como `D-6` en el
   fragmento con severidad `media` y `needs_adr: false`.
8. **La donación en Galicia no tiene bonificación ni deducción de cuota.** El art. 11 alcanza solo a las
   adquisiciones «mortis causa» del Grupo I. El fragmento lo declara en `out_of_scope` en lugar de
   inventar una bonificación que el texto fijado no contiene; el coeficiente 1 del art. 10 para los
   grupos I y II es lo que hace que la cuota tributaria coincida con la íntegra en el caso habitual.
9. **La tabla del art. 10 se transcribe con sus cuatro decimales** (1,0000 a 2,4000) y no se redondea:
   `money * decimal` redondea el importe, no el tipo (`ADR 003` §3.e.3). La regla de reducción del exceso
   del art. 22.2 del ISD **no** se traslada a Galicia: el texto gallego no la contiene.

### 10. Fuentes que faltan: qué entra como hecho del llamador

Ni la Ley 19/1991 (arts. 4.1 a 4.3 y 4.8: patrimonios protegidos, Patrimonio Histórico y exención de
empresas), ni la Ley 58/2003 (arts. 64 y siguientes: plazo de prescripción del art. 25 del ISD), ni la
Ley 2/2016 del suelo de Galicia, ni la Ley 11/2021 de recuperación de la tierra agraria, ni la Ley
11/2007 gallega de violencia de género están fijadas en `sources/`. Ninguna se reproduce ni se
parafrasea: cada una entra como hecho acreditado del llamador con su cita en el `note` del `consumes`
correspondiente, que es lo que `ADR 003` §4.2 manda. **Deuda de fuentes de la oleada**, para el
Integrador: la Ley 19/1991 es la única que puede llegar a cambiar un importe (los requisitos de la
exención del art. 4.8 condicionan el 95 % y el 99 % de las reducciones por empresa familiar).

### 11. Redondeo y aritmética

Se aplica `ADR 003` sin excepciones nuevas:

1. **Un solo redondeo por magnitud legal.** Los porcentajes del 95 %, 99 % y 100 % se aplican con un
   único producto sobre `money`; ninguna magnitud del fragmento encadena dos productos o divisiones.
2. **Comparaciones en `money`.** Los umbrales en euros de los arts. 8.Tres.b), 8.Tres.c), 8.Ocho.1,
   8.Ocho.2.a) y 8.Diez.a) son importes: se comparan en `money`, sin conversión. No hay en el fragmento
   ninguna condición del tipo «X supera el N % de Y» que exigiera comparar en `decimal`.
3. **Suelo en `$0` solo donde el texto lo sostiene.** La base liquidable (art. 20) y las reducciones
   (que nunca son negativas) se acotan; la base imponible (art. 9) y el importe de la deuda no
   deducible (art. 17) no.
4. **Sin regla AEAT inventada.** El ISD fijado no contiene ninguna regla de redondeo de cuotas: no se
   modela ninguna.

## Consecuencias

- **Tickets y tandas.** Cinco tickets estatales (`W5-ISD-01` a `W5-ISD-05`) y seis de la capa gallega
  (`W5-ISD-GA-01` a `W5-ISD-GA-06`). La tanda `W5-A` es paralela y de archivos disjuntos (los cinco
  estatales y los cuatro primeros gallegos); la tanda `W5-B` (tarifa y coeficiente gallegos) va después
  del merge de `W5-A` porque usa `Isd_state_tariff_and_tax` con `> Using` para compartir la enumeración
  de grupos.
- **Lo que el Coder no puede hacer.** No puede declarar tipos de escala propios, ni duplicar
  `IsdRelationshipGroup`, ni acotar a `$0` la base imponible, ni corregir el céntimo del sexto tramo de
  la escala gallega de los grupos III y IV, ni usar `> Using` entre módulos de su misma tanda.
- **Lo que el Oracle debe probar como mínimo.** Las cuatro combinaciones de la tabla de §2 (ISD del
  donatario, IRPF del perceptor y del donante), el límite de 60.000 euros en 59.999,99 / 60.000,00 /
  60.000,01, el de 30.000 euros de la base del IRPF del donatario, los de 118.750 y 237.500 euros de la
  reducción por nueva empresa, el de 250.000 de los incendios, las fronteras de los dieciséis tramos de
  la escala estatal y de las tres gallegas, los tres tramos de patrimonio preexistente de la tabla de
  coeficientes y la reducción del exceso del art. 22.2.
- **Dudas abiertas.** Ninguna que impida implementar: las siete registradas en
  `docs/wave5_backlog/isd_donaciones.json` (`D-1` a `D-7`) están resueltas en este ADR y citadas en los
  cierres `planner` de cada ticket, sin `needs_adr: true` ni severidad `alta`. La deuda de fuentes del
  §10 y el céntimo del art. 9.c) son las dos que un auditor debe volver a mirar.
