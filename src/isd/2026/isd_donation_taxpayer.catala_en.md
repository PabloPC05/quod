> Module Isd_donation_taxpayer

# W5-ISD-02 — Sujeto pasivo de la donación y presunciones de transmisión lucrativa

Sujeto pasivo de la donación (art. 5.b de la Ley 29/1987) y las dos presunciones de transmisión
lucrativa del art. 4, con el trámite de audiencia del art. 4.3, el plazo de prescripción al que
remite el art. 4.1 (art. 25) y el valor sobre el que se cuantifica la presunción del art. 4.2
(art. 9.1.b). El reverso del hecho imponible —la no sujeción del art. 3.2 para los incrementos que
obtienen las personas jurídicas— entra con su hecho propio y con el desenlace que el texto sí da,
y la clase de adquirente para la que ni la ley ni su desarrollo dan desenlace se publica como tal
(ADR 061).

Texto literal copiado sin modificar de `sources/isd_29_1987/2026/BOE-A-1987-28141.md` y, para el
desarrollo del precepto, de `sources/r_isd_1629_1991/2026/BOE-A-1991-27678.md`, las dos normas
fijadas en `sources/MANIFEST.json` para el ejercicio 2026. Se omiten las notas `<small>` de
consolidación del BOE, que no forman parte del texto articulado.

```catala-metadata
# Art. 5.b) de la Ley 29/1987: el contribuyente de la donación es el donatario. El art. 4
# añade dos presunciones de transmisión lucrativa que desplazan o confirman ese sujeto pasivo, y
# el art. 3.2 cierra el hecho imponible: «Los incrementos de patrimonio a que se refiere el número
# anterior, obtenidos por personas jurídicas, no están sujetos a este impuesto y se someterán al
# Impuesto sobre Sociedades». La ley ya lo dice por los dos lados —su art. 1 ciñe el tributo a los
# incrementos patrimoniales «obtenidos a título lucrativo por personas físicas» y su art. 3.2 excluye
# los que obtienen las personas jurídicas—, y el desarrollo lo repite: el art. 1.1 del Reglamento del
# Impuesto sobre Sucesiones y Donaciones (RD 1629/1991) escribe el mismo límite y su art. 1.2 declara
# que la obtención por personas jurídicas «no quedará sujeta». Los cuatro valores de la enumeración son
# los desenlaces de esos dos preceptos sobre una entrega ya calificada como lucrativa (ADR 012 §1
# y §4): el donatario o favorecido, el descendiente menor de la presunción del art. 4.2, la no
# sujeción del art. 3.2 cuando el adquirente es persona jurídica y la ausencia de desenlace cuando
# no es ni persona física ni persona jurídica, que es la clase que el texto fijado no resuelve
# (ADR 061 §1). El tercer valor no es una clase de contribuyente —ahí no hay contribuyente— y el
# cuarto no atribuye ninguna: se declaran en vez de publicar una categoría falsa (ADR 042 §1).
declaration enumeration IsdDonationTaxpayerKind:
  -- DoneeOrFavouredParty
  -- MinorDescendantUnderArticle4Two
  -- LegalEntityNotSubjectArticle3Two
  # Ni persona física del art. 5.b) ni persona jurídica del art. 3.2: comunidades de bienes,
  # herencias yacentes y demás entes del art. 35.4 de la Ley 58/2003. El precepto nombra solo a las
  # personas jurídicas, el art. 1.1 del Reglamento solo a las personas físicas y el art. 35.4 de la
  # Ley General Tributaria declara obligados a esos entes «en las leyes en que así se establezca»,
  # sin que la ley del impuesto lo establezca: el texto no da desenlace y el contrato no lo
  # inventa (ADR 061 §1.2).
  -- AcquirerNatureIndeterminate

declaration scope IsdDonationTaxpayer:
  # Art. 5 ISD: «Estarán obligados al pago del Impuesto a título de contribuyentes, cuando sean
  # personas físicas: [...] b) En las donaciones y demás transmisiones lucrativas «inter vivos»
  # equiparables, el donatario o el favorecido por ellas», leído con el art. 1.1 del Reglamento:
  # el tributo grava los incrementos «obtenidos a título lucrativo por personas físicas».
  input recipient_is_physical_person content boolean
  # Art. 3.2 ISD: «Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por
  # personas jurídicas, no están sujetos a este impuesto y se someterán al Impuesto sobre
  # Sociedades», y art. 1.2 del Reglamento: «La obtención por las personas jurídicas de los
  # incrementos de patrimonio a que se refiere este Impuesto no quedará sujeta al mismo y se
  # someterá al Impuesto sobre Sociedades». Es un hecho propio del precepto y no el reverso de
  # «persona física»: un ente sin personalidad jurídica no es una persona jurídica (ADR 061 §1.1).
  input recipient_is_legal_person content boolean
  # Art. 4.1 ISD: «Se presumirá la existencia de una transmisión lucrativa cuando de los
  # registros fiscales o de los datos que obren en la Administración resultare la disminución
  # del patrimonio de una persona y simultáneamente o con posterioridad, pero siempre dentro
  # del plazo de prescripción del artículo 25, el incremento patrimonial correspondiente en el
  # cónyuge, descendientes, herederos o legatarios».
  input wealth_decrease_recorded_by_administration content boolean
  input related_party_wealth_increase_within_prescription content boolean
  # Art. 4.2 ISD: adquisiciones a título oneroso de los ascendientes como representantes de los
  # descendientes menores de edad, «a menos que se pruebe la previa existencia de bienes o
  # medios suficientes del menor para realizarla y su aplicación a este fin».
  input onerous_acquisition_by_ascendant_as_minor_representative content boolean
  input minor_had_sufficient_prior_means_and_applied_them content boolean
  # Art. 4.3 ISD: «Las presunciones a que se refieren los números anteriores se pondrán en
  # conocimiento de los interesados para que puedan formular cuantas alegaciones y pruebas
  # estimen convenientes a su derecho, antes de girar las liquidaciones correspondientes».
  input presumption_communicated_before_liquidation content boolean
  # Art. 4.2 ISD: la presunción alcanza al «valor de los bienes o derechos transmitidos».
  input transferred_assets_and_rights_value content money
  internal article_4_1_presumption_applies content boolean
  internal article_4_2_presumption_applies content boolean
  # Art. 5.b) ISD: el desenlace del art. 5.b) se publica como hecho propio porque la base
  # presumida del art. 4.2 solo se publica sobre un adquirente que el texto resuelve como
  # contribuyente; el interno evita repetir la tabla de la enumeración en la condición de la
  # base (ADR 061 §1.3).
  internal acquirer_is_contributor content boolean
  # Art. 5.b), art. 3.2 y art. 35.4 LGT: un valor por desenlace, sin categorías falsas.
  # `DoneeOrFavouredParty` cuando el perceptor es persona física y no se cumple la presunción del
  # art. 4.2; `MinorDescendantUnderArticle4Two` cuando se cumple la del art. 4.2 sobre un perceptor
  # que es persona física —el menor es persona física por definición del propio precepto
  # (ADR 061 §1.5)—;
  # `LegalEntityNotSubjectArticle3Two` cuando el adquirente es persona jurídica y sus incrementos
  # «no están sujetos a este impuesto» (art. 3.2); `AcquirerNatureIndeterminate` cuando el
  # adquirente no es ni persona física ni persona jurídica y el texto fijado no da desenlace. La no
  # sujeción es excepción de la presunción del art. 4.2 —y, por la cadena, de la regla general— porque
  # el hecho imponible se
  # cierra antes de presumir: así, un llamador que afirme a la vez la presunción del art. 4.2 y una
  # persona jurídica obtiene la no sujeción y la presunción como hecho, sin categoría falsa y sin
  # que el modelo invente una precedencia que el texto no discute (ADR 042 §1). La clase sin
  # desenlace es la regla básica del *scope*, de modo que ninguna condición negativa tiene que
  # silenciar un `Conflict` (AGENTS.md §1.2; ADR 061 §1.2).
  output taxpayer_kind content IsdDonationTaxpayerKind
  # Art. 5.b) ISD y art. 3.2 ISD: la obligación de pago se afirma solo sobre un adquirente que el
  # texto resuelve. `Present content true` con el donatario o el favorecido persona física
  # (art. 5.b); `Present content false` con la persona jurídica, cuyos incrementos «no están sujetos
  # a este impuesto» (art. 3.2); y `Absent` cuando el adquirente no es ni una cosa ni la otra, porque
  # ahí el texto fijado no dice si hay obligación y un `false` afirmaría la no sujeción que el
  # art. 3.2 concede solo a las personas jurídicas (ADR 061 §1.3).
  output obligation_to_pay_tax content optional of boolean
  output presumption_of_lucrative_transmission content boolean
  # Art. 4 ISD: de los dos números del precepto solo el 4.2 cuantifica la adquisición —«se
  # presumirá la existencia de una transmisión lucrativa a favor de éstos por el valor de los
  # bienes o derechos transmitidos»—. El apartado 1 presume «la existencia de una transmisión
  # lucrativa» y no fija importe: con esa presunción la salida es `Absent` y la base imponible
  # se determina por el art. 9.1.b) como en cualquier otra donación (ADR 031 §1.1). La base solo
  # se publica sobre un adquirente sujeto: con la no sujeción del art. 3.2 y con la clase que el
  # texto no resuelve, la salida es `Absent`, porque el art. 4.2 cuantifica una transmisión «a
  # favor de éstos» y un incremento no sujeto no tiene base consumible. La discriminación del
  # desenlace la publica `taxpayer_kind` (ADR 042 §1.3 y ADR 061 §1.3).
  output presumed_taxable_base content optional of money
  output presumption_duly_communicated content boolean
```

Contrato de las entradas, con su cita:

- `recipient_is_physical_person`: el llamador acredita que el adquirente es persona física, que es
  la condición subjetiva del art. 5 («cuando sean personas físicas») y el límite que el art. 1.1
  del Reglamento escribe sobre el objeto del tributo («grava los incrementos de patrimonio
  obtenidos a título lucrativo por personas físicas»).
- `recipient_is_legal_person`: el llamador acredita que el adquirente es persona jurídica, que es
  el supuesto del art. 3.2 y del art. 1.2 del Reglamento. Es un hecho propio y no el reverso de
  «persona física»: una comunidad de bienes o una herencia yacente no es persona jurídica y el
  contrato no las declara como tales (ADR 061 §1.1).
- `wealth_decrease_recorded_by_administration`: el llamador aporta el hecho de que «de los
  registros fiscales o de los datos que obren en la Administración resultare la disminución del
  patrimonio de una persona» (art. 4.1). Es un dato administrativo, no una estimación del módulo.
- `related_party_wealth_increase_within_prescription`: el llamador aporta el incremento
  patrimonial del cónyuge, descendientes, herederos o legatarios ya situado dentro del plazo de
  prescripción del art. 25 (art. 4.1).
- `onerous_acquisition_by_ascendant_as_minor_representative`: el llamador acredita la adquisición
  «a título oneroso realizadas por los ascendientes como representantes de los descendientes
  menores de edad» (art. 4.2, que concuerda con «las adquisiciones»).
- `minor_had_sufficient_prior_means_and_applied_them`: el llamador acredita la excepción del
  art. 4.2, «que se pruebe la previa existencia de bienes o medios suficientes del menor para
  realizarla y su aplicación a este fin». No es un importe comparable: la ley exige una prueba.
- `presumption_communicated_before_liquidation`: el llamador aporta el trámite del art. 4.3, que
  las presunciones se pusieron «en conocimiento de los interesados [...] antes de girar las
  liquidaciones correspondientes».
- `transferred_assets_and_rights_value`: importe de «los bienes o derechos transmitidos» sobre el
  que el art. 4.2 cuantifica la presunción. Llega ya calculado desde
  `IsdDonationAssetValue.asset_value` (ticket W5-ISD-03, art. 9.1.b ISD) como importe legal: este
  módulo no practica ninguna operación aritmética con él, así que no hay redondeo que aplicar.

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **La presunción es una salida, no una condición del hecho imponible.** El art. 4.1 presume el
   título lucrativo y no el sujeto pasivo: el contribuyente sigue siendo el del art. 5.b). Por eso
   `presumption_of_lucrative_transmission` se publica aparte de `taxpayer_kind` (`ADR 012` §4.1).
2. **El sujeto pasivo de la presunción del art. 4.2 es el menor.** El texto presume la transmisión
   «a favor de éstos», es decir del descendiente menor, y de ahí el segundo valor de
   `IsdDonationTaxpayerKind`. Se modela con `label`/`exception` encadenados: la regla básica es la
   clase sin desenlace y el art. 4.2 es la excepción de la del art. 5.b), nunca una hermana
   (`ADR 003` §4.3, `ADR 061` §1.2).
3. **La prueba del menor destruye la presunción, no la adquisición.** El art. 4.2 presume «a menos
   que se pruebe»; el módulo aplica esa excepción con una condición explícita sobre el hecho
   probado, sin negar la condición de la regla general (`AGENTS.md` §1.2).
4. **La presunción del art. 4.2 exige un perceptor persona física.** El precepto presume la
   transmisión «a favor de éstos», los descendientes menores de edad, y un menor es persona física:
   la condición del `label` del art. 4.2 es la presunción **y** la condición subjetiva del art. 5.b),
   de modo que un llamador que afirme la presunción con un adquirente que no es persona física no ve
   publicada una categoría de contribuyente que el texto no le atribuye. La presunción se sigue
   publicando como hecho en `presumption_of_lucrative_transmission` y el desenlace queda en la clase
   que el texto resuelve para ese adquirente (`ADR 061` §1.5).
5. **El importe presumido es `optional of money` y solo lo publica el art. 4.2 sobre un adquirente
   sujeto.** Sin presunción devuelve `Absent` y no `$0`, porque un cero afirmaría que la presunción
   existe con base nula (`ADR 012` §4.2), y con la presunción del art. 4.1 también devuelve
   `Absent`: ese número presume el título y no fija importe, de modo que su base se determina por el
   art. 9.1.b) como en cualquier otra donación (`ADR 031` §1.1). Con la no sujeción del art. 3.2
   devuelve `Absent` aunque el llamador afirme los hechos del art. 4.2: no hay base que consumir y
   el módulo no convierte la no sujeción en una donación gratuita por defecto (`ADR 042` §1.3).
6. **El signo del valor transmitido se conserva.** El art. 4.2 no acota la base a cero, así que no
   se recorta con `Money.max` (`ADR 003` §4.1). Un importe negativo es un dato fuera de dominio del
   llamador y se documenta como tal, sin enmascararlo (`ADR 003` §4.4).
7. **El art. 4.3 no condiciona la cuota.** Se publica `presumption_duly_communicated` para que el
   llamador pueda rechazar una liquidación girada sin oír al interesado, pero no entra en ningún
   cálculo (`ADR 012` §4.4). Sin presunción no hay trámite que cumplir y la salida es `true`: el
   art. 4.3 se refiere a «las presunciones a que se refieren los números anteriores».
8. **El plazo del art. 25 no se computa.** Se remite a los «artículos 64 y siguientes de la Ley
   General Tributaria», que es la Ley 58/2003, fijada en
   `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`: lo que este módulo no hace es computar el plazo
   —dies a quo, interrupciones y su cómputo—, que es materia de la capa LGT (Oleada 6), de modo que
   el hecho entra ya valorado en `related_party_wealth_increase_within_prescription` (`ADR 012`
   §4.5, `ADR 003` §4.2).
9. **La no sujeción del art. 3.2 se declara, no se disfraza de contribuyente.** Con un adquirente
   persona jurídica los incrementos «no están sujetos a este impuesto y se someterán al Impuesto
   sobre Sociedades», así que no hay contribuyente del art. 5 que publicar: `taxpayer_kind` devuelve
   el tercer valor de la enumeración, `LegalEntityNotSubjectArticle3Two`, y `obligation_to_pay_tax`
   devuelve `Present content false`, que es lo que el art. 3.2 concede —los incrementos no están
   sujetos—. Las dos salidas dicen lo mismo desde dos preceptos distintos —no hay obligación y no
   hay sujeto—, y ninguna afirma una categoría que el texto no reconoce (`ADR 042` §1,
   `ADR 061` §1.3).
10. **La no sujeción del art. 3.2 va por delante de la presunción del art. 4.2.** El art. 3.2 excluye
   el incremento del hecho imponible y el art. 4 presume un título dentro de él, así que no puede
   crear sujeción donde el texto dice que no la hay: la regla del art. 5.b) se declara excepción de
   la clase sin desenlace, la del art. 4.2, excepción de la del art. 5.b) y la del art. 3.2,
   excepción de la del art. 4.2, de modo que con un llamador que afirme las dos cosas a la vez
   `taxpayer_kind` publica la no sujeción con la presunción como hecho, en vez de una
   `ConflictError` que el modelo no podría explicar (`ADR 042` §1). El orden no está en el BOE —el
   art. 5.b) y el 3.2 no discuten precedencia— y se documenta aquí como decisión de modelado, no
   como lectura literal.
11. **La base presumida no se publica sobre un adquirente no sujeto.** El art. 4.2 cuantifica la
    presunción «a favor de éstos», los descendientes menores, y el art. 3.2 declara que los
    incrementos obtenidos por una persona jurídica «no están sujetos a este impuesto». Publicar
    `Present` en ese vértice entregaría al llamador una base consumible de una donación que la ley
    no grava y convertiría la no sujeción en una donación gratuita por defecto. El contrato resuelve
    la salida como `optional`: `Absent` cuando no hay sujeto, con el desenlace discriminado en
    `taxpayer_kind` (`ADR 042` §1.3). Los hechos contradictorios del llamador no se ocultan —la
    presunción se sigue publicando como hecho en `presumption_of_lucrative_transmission`—, pero no se
    convierten en importe.
12. **El hecho del art. 3.2 es propio y no el reverso de «persona física».** El contrato recibe
    `recipient_is_legal_person` por su nombre, como ya hacía el adaptador gallego de la misma cadena
    (`ADR 042` §2), porque «no persona física» alcanza también a las comunidades de bienes y a las
    herencias yacentes, que el art. 3.2 no nombra (`ADR 061` §1.1). Un llamador que afirme a la vez
    las dos condiciones se contradice: el modelo no elige por precedencia una naturaleza imposible y
    el art. 3.2 gobierna, que es lo que ya decidía el punto 10.
13. **La clase que ni el art. 5.b) ni el art. 3.2 resuelven se publica como tal.** `taxpayer_kind`
    devuelve `AcquirerNatureIndeterminate` y `obligation_to_pay_tax`, `Absent`: el art. 1.1 del
    Reglamento ciñe el tributo a los incrementos obtenidos por personas físicas, el art. 3.2 excluye
    los de las personas jurídicas y el art. 35.4 de la Ley 58/2003 deja a los entes sin personalidad
    jurídica como obligados «en las leyes en que así se establezca», sin que la ley del impuesto lo
    establezca. Ni un booleano `false` ni un valor de contribuyente inventado caben ahí: la salida
    determinada sería exactamente la clase de afirmación que el texto no sostiene (`ADR 061` §1.2 y
    §1.3). La atribución de la adquisición a los comuneros o a los partícipes —régimen de atribución
    de rentas— no se modela aquí y queda declarada fuera de alcance.

## Artículo 1. Naturaleza y objeto.

El Impuesto sobre Sucesiones y Donaciones, de naturaleza directa y subjetiva, grava los incrementos patrimoniales obtenidos a título lucrativo por personas físicas, en los términos previstos en la presente Ley.

El artículo abre el tributo por el lado del que obtiene el incremento y no por el del que lo entrega:
«personas físicas». Es la pieza que el art. 3.2 no deroga y que el desarrollo del precepto repite
(§ siguiente). Con ella el contrato puede afirmar que la sujeción alcanza al adquirente persona física
y que la no sujeción del art. 3.2 se concede a la persona jurídica, sin deducir la una del reverso de
la otra: la clase que no es ni una cosa ni la otra no queda descrita por ninguno de los dos preceptos
y por eso el *scope* la publica como indeterminada (`ADR 061` §1).

## Artículo 3. Hecho imponible.

2\. Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por personas jurídicas, no están sujetos a este impuesto y se someterán al Impuesto sobre Sociedades.

El apartado 2 cierra el hecho imponible para las personas jurídicas: el incremento que obtienen no
está sujeto al impuesto y se grava por el Impuesto sobre Sociedades. Es el precepto que sostiene el
tercer valor de `IsdDonationTaxpayerKind` y la frontera que el contrato declara en
`recipient_is_legal_person`.

## El desarrollo del art. 3.2 (Reglamento del impuesto, RD 1629/1991)

###### Art. 1. Naturaleza y objeto.

1\. El Impuesto sobre Sucesiones y Donaciones, de naturaleza directa y subjetiva, grava los incrementos de patrimonio obtenidos a título lucrativo por personas físicas en los términos establecidos en la Ley 29/1987, de 18 de diciembre, y en este Reglamento.

2\. La obtención por las personas jurídicas de los incrementos de patrimonio a que se refiere este Impuesto no quedará sujeta al mismo y se someterá al Impuesto sobre Sociedades.

###### Art. 2. Concepto de incremento de patrimonio.

Es incremento de patrimonio sujeto al Impuesto sobre Sucesiones y Donaciones toda incorporación de bienes y derechos que se produzca en el patrimonio de una persona física cuando tenga su causa en la realización de alguno de los hechos imponibles configurados en la Ley y en este Reglamento como determinantes del nacimiento de la obligación tributaria.

El desarrollo escribe el mismo límite por los dos lados: el apartado 1 del art. 1 dice a quién alcanza
el tributo —los incrementos obtenidos «por personas físicas»— y su apartado 2 repite la exclusión de
la ley para las personas jurídicas. Ninguno de los dos preceptos nombra a los entes sin personalidad
jurídica, y el art. 2 vuelve a ceñir el incremento sujeto al patrimonio «de una persona física». Con
esas tres piezas el contrato puede afirmar la sujeción de la persona física y la no sujeción de la
persona jurídica sin deducir la una del reverso de la otra, y no puede afirmar nada de la clase que
el texto no nombra: por eso `AcquirerNatureIndeterminate` y por eso `obligation_to_pay_tax` es
`optional` (`ADR 061` §1).

## Artículo 4. Presunciones de hechos imponibles.

1\. Se presumirá la existencia de una transmisión lucrativa cuando de los registros fiscales o de los datos que obren en la Administración resultare la disminución del patrimonio de una persona y simultáneamente o con posterioridad, pero siempre dentro del plazo de prescripción del artículo 25, el incremento patrimonial correspondiente en el cónyuge, descendientes, herederos o legatarios.

2\. En las adquisiciones a título oneroso realizadas por los ascendientes como representantes de los descendientes menores de edad, se presumirá la existencia de una transmisión lucrativa a favor de éstos por el valor de los bienes o derechos transmitidos, a menos que se pruebe la previa existencia de bienes o medios suficientes del menor para realizarla y su aplicación a este fin.

3\. Las presunciones a que se refieren los números anteriores se pondrán en conocimiento de los interesados para que puedan formular cuantas alegaciones y pruebas estimen convenientes a su derecho, antes de girar las liquidaciones correspondientes.

La presunción del apartado 1 exige los dos hechos a la vez y que el incremento del relacionado
caiga dentro del plazo de prescripción; la del apartado 2 se refiere al «valor de los bienes o
derechos transmitidos», que es el importe que el módulo recibe ya calculado.

## Artículo 5. Sujetos pasivos.

Estarán obligados al pago del Impuesto a título de contribuyentes, cuando sean personas físicas:

a) En las adquisiciones «mortis causa», los causahabientes.

b) En las donaciones y demás transmisiones lucrativas «inter vivos» equiparables, el donatario o el favorecido por ellas.

c) En los seguros sobre la vida, los beneficiarios.

La letra b) fija el contribuyente de la donación; las letras a) y c) quedan fuera del alcance de
la Oleada 5B, que solo modela la donación.

## Artículo 25. Prescripción.

1\. La prescripción se aplicará de acuerdo con lo previsto en los artículos 64 y siguientes de la Ley General Tributaria.

2\. En el supuesto de escrituras autorizadas por funcionarios extranjeros, el plazo de prescripción se computará desde la fecha de su presentación ante cualquier Administración española, salvo que un Tratado, Convenio o Acuerdo Internacional, suscrito por España, fije otra fecha para el inicio de dicho plazo.

El apartado 1 se remite a la Ley 58/2003, General Tributaria, fijada en
`sources/lgt_58_2003/2026/BOE-A-2003-23186.md`: el cómputo del plazo es materia de esa capa y no
se practica aquí; el hecho entra ya valorado en
`related_party_wealth_increase_within_prescription`.

## Artículo 9. Base imponible.

b) En las donaciones y demás transmisiones lucrativas ''inter vivos'' equiparables, el valor neto de los bienes y derechos adquiridos, entendiéndose como tal el valor de los bienes y derechos minorado por las cargas y deudas que fueren deducibles.

El valor neto del art. 9.1.b) es la magnitud de la que procede el valor de los bienes y derechos
transmitidos que cuantifica la presunción del art. 4.2; su cálculo pertenece a
`IsdDonationTaxableBase` (ticket W5-ISD-03).

```catala
scope IsdDonationTaxpayer:
  # Art. 4.1 ISD: la presunción exige a la vez «la disminución del patrimonio de una persona»
  # acreditada por la Administración y «el incremento patrimonial correspondiente en el cónyuge,
  # descendientes, herederos o legatarios», y que este último ocurra «siempre dentro del plazo de
  # prescripción del artículo 25».
  definition article_4_1_presumption_applies equals
    wealth_decrease_recorded_by_administration
    and related_party_wealth_increase_within_prescription

  # Art. 4.2 ISD: la transmisión lucrativa «a favor de éstos [...] se presumirá [...] a menos que
  # se pruebe la previa existencia de bienes o medios suficientes del menor para realizarla y su
  # aplicación a este fin». La prueba del menor es la excepción del precepto y se aplica como
  # condición explícita, sin negar la condición de la regla general (AGENTS.md §1.2).
  definition article_4_2_presumption_applies equals
    if minor_had_sufficient_prior_means_and_applied_them then false
    else onerous_acquisition_by_ascendant_as_minor_representative

  # Art. 3.2 ISD, art. 1.1 y 1.2 del Reglamento y art. 35.4 de la Ley 58/2003: la clase de
  # adquirente para la que el texto fijado no da desenlace. Es la regla básica del *scope* y no una
  # negación puesta para silenciar un `Conflict` (AGENTS.md §1.2): el art. 1.1 del Reglamento ciñe
  # el tributo a los incrementos «obtenidos a título lucrativo por personas físicas», el art. 3.2
  # excluye los que obtienen las personas jurídicas y el art. 35.4 LGT deja a los entes sin
  # personalidad jurídica como obligados «en las leyes en que así se establezca», que no es la ley
  # del impuesto. Con los dos hechos del perceptor en falso —ni persona física ni persona
  # jurídica— no hay desenlace que publicar (ADR 061 §1.2).
  label acquirer_nature_indeterminate
  definition taxpayer_kind equals AcquirerNatureIndeterminate

  # Art. 5 ISD, letra b): «En las donaciones y demás transmisiones lucrativas «inter vivos»
  # equiparables, el donatario o el favorecido por ellas», con la condición subjetiva de la propia
  # letra —«cuando sean personas físicas»— y el art. 1.1 del Reglamento, que escribe el mismo
  # límite sobre el objeto del tributo.
  label donee_or_favoured_party_art_5_b
  exception acquirer_nature_indeterminate
  definition taxpayer_kind
  under condition recipient_is_physical_person
  consequence equals DoneeOrFavouredParty

  # Art. 4.2 ISD: la presunción es «a favor de éstos», los descendientes menores representados
  # por el ascendiente, que pasan a ser el sujeto pasivo de la adquisición (ADR 012 §4.2). El
  # perceptor de la presunción es un menor, que es persona física: un llamador que afirme la
  # presunción y un adquirente que no lo es se contradice, y el *scope* no publica al menor como
  # contribuyente de una adquisición que no es suya (ADR 061 §1.5).
  label minor_descendant_art_4_2
  exception donee_or_favoured_party_art_5_b
  definition taxpayer_kind
  under condition article_4_2_presumption_applies and recipient_is_physical_person
  consequence equals MinorDescendantUnderArticle4Two

  # Art. 3.2 ISD: «Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por
  # personas jurídicas, no están sujetos a este impuesto y se someterán al Impuesto sobre
  # Sociedades», y art. 1.2 del Reglamento, que lo repite sobre el objeto del tributo. No es una
  # clase de contribuyente del art. 5.b) sino la no sujeción, y por eso se declara como valor
  # propio: con la enumeración anterior el módulo publicaba `DoneeOrFavouredParty` con un perceptor
  # que no puede ser contribuyente (ADR 042 §1). Es la excepción de la presunción del art. 4.2 —y,
  # por la cadena, de la regla general— porque un incremento no sujeto no puede quedar sujeto por
  # una presunción: el hecho impositivo se cierra antes. La condición es la del precepto,
  # «obtenidos por personas jurídicas», declarada como hecho propio en `recipient_is_legal_person`
  # y no deducida del reverso de «persona física», que también alcanzaría a los entes sin
  # personalidad jurídica (ADR 061 §1.1).
  label legal_entity_not_subject_art_3_2
  exception minor_descendant_art_4_2
  definition taxpayer_kind
  under condition recipient_is_legal_person
  consequence equals LegalEntityNotSubjectArticle3Two

  # Art. 5.b) ISD: la base presumida del art. 4.2 solo se publica sobre un adquirente que el texto
  # resuelve como contribuyente. El interno discrimina la enumeración una vez, para no repetir su
  # tabla en cada salida que depende del desenlace (ADR 061 §1.3).
  definition acquirer_is_contributor equals
    match taxpayer_kind with pattern
    -- DoneeOrFavouredParty: true
    -- MinorDescendantUnderArticle4Two: true
    -- LegalEntityNotSubjectArticle3Two: false
    -- AcquirerNatureIndeterminate: false

  # Art. 5 ISD, letra b): la obligación de pagar «a título de contribuyentes» se afirma sobre una
  # entrega **ya calificada** como donación o transmisión lucrativa «inter vivos» equiparable: la
  # calificación es del llamador (ADR 012 §1 y §4; `W5-ISD-01`) y este *scope* solo publica el
  # requisito del precepto, sin reclasificar la entrega. Por eso se invoca sobre un título lucrativo
  # ya afirmado y no sobre el vértice en que una presunción del art. 4 queda rebatida, que no es un
  # supuesto regulado suyo (ADR 031 §1.2). Con una persona jurídica no hay contribuyente por este
  # impuesto (art. 3.2 ISD) y la obligación es `Present content false`; con la clase que ni el
  # art. 5.b) ni el art. 3.2 resuelven no hay obligación acreditada y la salida es `Absent`, no un
  # `false` que afirmaría una no sujeción que el texto concede solo a las personas jurídicas
  # (ADR 061 §1.3).
  definition obligation_to_pay_tax equals
    match taxpayer_kind with pattern
    -- DoneeOrFavouredParty: Present content true
    -- MinorDescendantUnderArticle4Two: Present content true
    -- LegalEntityNotSubjectArticle3Two: Present content false
    -- AcquirerNatureIndeterminate: Absent

  # Art. 4 ISD: «Se presumirá la existencia de una transmisión lucrativa» en los dos números del
  # precepto; la presunción alcanza al título y no al sujeto pasivo (ADR 012 §4.1).
  definition presumption_of_lucrative_transmission equals
    article_4_1_presumption_applies or article_4_2_presumption_applies

  # Art. 4 ISD: de los dos números del precepto solo el 4.2 cuantifica la adquisición —«se presumirá
  # la existencia de una transmisión lucrativa a favor de éstos **por el valor de los bienes o
  # derechos transmitidos**» (`:138`)—. El apartado 1 presume «la existencia de una transmisión
  # lucrativa» y no fija importe (`:136`), así que el importe del 4.2 no se traslada al 4.1: sería
  # cuantificar la base de una transmisión presumida con la magnitud del apartado siguiente, y la
  # base de esa presunción se determina por el art. 9.1.b) como en cualquier otra donación
  # (`IsdDonationTaxableBase`, `W5-ISD-03`; ADR 031 §1.1). Por eso la rama `Present content …` queda
  # reservada a la presunción del art. 4.2 y con la del 4.1 la salida es `Absent`. Sin presunción
  # devuelve `Absent`, no `$0`: un cero afirmaría una presunción de base nula (ADR 012 §4.2 y
  # ADR 003 §4.2). El signo del importe se conserva: el art. 4.2 no acota el valor a cero, y un
  # importe negativo es un dato fuera de dominio del llamador (ADR 003 §4.1 y §4.4).
  # Art. 3.2 ISD: sobre un adquirente no sujeto la presunción del art. 4.2 no publica base
  # consumible. La condición mira el desenlace ya discriminado en `taxpayer_kind` y no crea una
  # segunda vía de sujeción: la base de una transmisión a favor del descendiente menor no se
  # traslada a un patrimonio que el texto declara no sujeto, ni a una clase que el texto no resuelve
  # (ADR 042 §1.3 y ADR 061 §1.3).
  definition presumed_taxable_base equals
    if article_4_2_presumption_applies and acquirer_is_contributor then
      Present content transferred_assets_and_rights_value
    else Absent

  # Art. 4.3 ISD: «Las presunciones a que se refieren los números anteriores se pondrán en
  # conocimiento de los interesados [...] antes de girar las liquidaciones correspondientes». Se
  # refiere a las presunciones ya existentes: sin presunción no hay trámite que cumplir y la
  # salida es `true`. No condiciona la cuota (ADR 012 §4.4).
  definition presumption_duly_communicated equals
    if presumption_of_lucrative_transmission then presumption_communicated_before_liquidation
    else true
```
