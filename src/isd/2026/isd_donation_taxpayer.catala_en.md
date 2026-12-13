> Module Isd_donation_taxpayer

# W5-ISD-02 — Sujeto pasivo de la donación y presunciones de transmisión lucrativa

Sujeto pasivo de la donación (art. 5.b de la Ley 29/1987) y las dos presunciones de transmisión
lucrativa del art. 4, con el trámite de audiencia del art. 4.3, el plazo de prescripción al que
remite el art. 4.1 (art. 25) y el valor sobre el que se cuantifica la presunción del art. 4.2
(art. 9.1.b).

Texto literal copiado sin modificar de `sources/isd_29_1987/2026/BOE-A-1987-28141.md`, la norma
fijada en `sources/MANIFEST.json` para el ejercicio 2026. Se omiten las notas `<small>` de
consolidación del BOE, que no forman parte del texto articulado.

```catala-metadata
# Art. 5.b) de la Ley 29/1987: el contribuyente de la donación es el donatario. El art. 4
# añade dos presunciones de transmisión lucrativa que desplazan o confirman ese sujeto pasivo.
declaration enumeration IsdDonationTaxpayerKind:
  -- DoneeOrFavouredParty
  -- MinorDescendantUnderArticle4Two

declaration scope IsdDonationTaxpayer:
  # Art. 5 ISD: «Estarán obligados al pago del Impuesto a título de contribuyentes, cuando sean
  # personas físicas: [...] b) En las donaciones y demás transmisiones lucrativas «inter vivos»
  # equiparables, el donatario o el favorecido por ellas».
  input recipient_is_physical_person content boolean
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
  output taxpayer_kind content IsdDonationTaxpayerKind
  # Art. 5.b) ISD: la obligación de pago se afirma sobre una entrega ya calificada como
  # donación o transmisión lucrativa «inter vivos» equiparable —la calificación es del
  # llamador (ADR 012 §1 y §4; `W5-ISD-01`)— y publica el requisito de la letra b): que el
  # perceptor sea persona física. No reclasifica la entrega ni niega la obligación en el
  # vértice en que una presunción del art. 4 queda rebatida (ADR 031 §2.2).
  output obligation_to_pay_tax content boolean
  output presumption_of_lucrative_transmission content boolean
  # Art. 4 ISD: de los dos números del precepto solo el 4.2 cuantifica la adquisición —«se
  # presumirá la existencia de una transmisión lucrativa a favor de éstos por el valor de los
  # bienes o derechos transmitidos»—. El apartado 1 presume «la existencia de una transmisión
  # lucrativa» y no fija importe: con esa presunción la salida es `Absent` y la base imponible
  # se determina por el art. 9.1.b) como en cualquier otra donación (ADR 031 §2.1).
  output presumed_taxable_base content optional of money
  output presumption_duly_communicated content boolean
```

Contrato de las entradas, con su cita:

- `recipient_is_physical_person`: el llamador acredita que el adquirente es persona física, que es
  la condición subjetiva del art. 5 («cuando sean personas físicas»). Con una persona jurídica no
  hay contribuyente por este impuesto (art. 3.2 ISD, `ADR 012` §3).
- `wealth_decrease_recorded_by_administration`: el llamador aporta el hecho de que «de los
  registros fiscales o de los datos que obren en la Administración resultare la disminución del
  patrimonio de una persona» (art. 4.1). Es un dato administrativo, no una estimación del módulo.
- `related_party_wealth_increase_within_prescription`: el llamador aporta el incremento
  patrimonial del cónyuge, descendientes, herederos o legatarios ya situado dentro del plazo de
  prescripción del art. 25 (art. 4.1).
- `onerous_acquisition_by_ascendant_as_minor_representative`: el llamador acredita la adquisición
  «a título oneroso realizada por los ascendientes como representantes de los descendientes
  menores de edad» (art. 4.2).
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
   `IsdDonationTaxpayerKind`. Se modela con `label`/`exception` encadenados: la regla general es la
   del art. 5.b) y la del art. 4.2 es su excepción, nunca una hermana (`ADR 003` §4.3).
3. **La prueba del menor destruye la presunción, no la adquisición.** El art. 4.2 presume «a menos
   que se pruebe»; el módulo aplica esa excepción con una condición explícita sobre el hecho
   probado, sin negar la condición de la regla general (`AGENTS.md` §1.2).
4. **El importe presumido es `optional of money` y solo lo publica el art. 4.2.** Sin presunción
   devuelve `Absent` y no `$0`, porque un cero afirmaría que la presunción existe con base nula
   (`ADR 012` §4.2), y con la presunción del art. 4.1 también devuelve `Absent`: ese número presume
   el título y no fija importe, de modo que su base se determina por el art. 9.1.b) como en
   cualquier otra donación (`ADR 031` §2.1).
5. **El signo del valor transmitido se conserva.** El art. 4.2 no acota la base a cero, así que no
   se recorta con `Money.max` (`ADR 003` §4.1). Un importe negativo es un dato fuera de dominio del
   llamador y se documenta como tal, sin enmascararlo (`ADR 003` §4.4).
6. **El art. 4.3 no condiciona la cuota.** Se publica `presumption_duly_communicated` para que el
   llamador pueda rechazar una liquidación girada sin oír al interesado, pero no entra en ningún
   cálculo (`ADR 012` §4.4). Sin presunción no hay trámite que cumplir y la salida es `true`: el
   art. 4.3 se refiere a «las presunciones a que se refieren los números anteriores».
7. **El plazo del art. 25 no se computa.** Se remite a los «artículos 64 y siguientes de la Ley
   General Tributaria», que no está fijada en `sources/`: el hecho entra ya valorado
   (`ADR 012` §4.5, `ADR 003` §4.2).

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

El apartado 1 se remite a la Ley General Tributaria, que no está fijada en `sources/`: el plazo no
se computa aquí y el hecho entra ya valorado en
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

  # Art. 5 ISD, letra b): «En las donaciones y demás transmisiones lucrativas «inter vivos»
  # equiparables, el donatario o el favorecido por ellas».
  label donee_or_favoured_party_art_5_b
  definition taxpayer_kind equals DoneeOrFavouredParty

  # Art. 4.2 ISD: la presunción es «a favor de éstos», los descendientes menores representados
  # por el ascendiente, que pasan a ser el sujeto pasivo de la adquisición (ADR 012 §4.2).
  label minor_descendant_art_4_2
  exception donee_or_favoured_party_art_5_b
  definition taxpayer_kind
  under condition article_4_2_presumption_applies
  consequence equals MinorDescendantUnderArticle4Two

  # Art. 5 ISD, letra b): la obligación de pagar «a título de contribuyentes» se afirma sobre una
  # entrega **ya calificada** como donación o transmisión lucrativa «inter vivos» equiparable: la
  # calificación es del llamador (ADR 012 §1 y §4; `W5-ISD-01`) y este *scope* solo publica el
  # requisito de la letra —«cuando sean personas físicas»—, sin reclasificar la entrega. Por eso
  # se invoca sobre un título lucrativo ya afirmado y no sobre el vértice en que una presunción del
  # art. 4 queda rebatida, que no es un supuesto regulado suyo (ADR 031 §2.2). Con una persona
  # jurídica no hay contribuyente por este impuesto (art. 3.2 ISD).
  definition obligation_to_pay_tax equals recipient_is_physical_person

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
  # (`IsdDonationTaxableBase`, `W5-ISD-03`; ADR 031 §2.1). Por eso la rama `Present content …` queda
  # reservada a la presunción del art. 4.2 y con la del 4.1 la salida es `Absent`. Sin presunción
  # devuelve `Absent`, no `$0`: un cero afirmaría una presunción de base nula (ADR 012 §4.2 y
  # ADR 003 §4.2). El signo del importe se conserva: el art. 4.2 no acota el valor a cero, y un
  # importe negativo es un dato fuera de dominio del llamador (ADR 003 §4.1 y §4.4).
  definition presumed_taxable_base equals
    if article_4_2_presumption_applies then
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
