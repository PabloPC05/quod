> Using Isd_donation_taxpayer

# Tests (Oracle) — W5-ISD-02 Sujeto pasivo de la donación y presunciones de transmisión lucrativa

Casos del **Oracle ciego**: cada valor esperado está deducido a mano del texto legal fijado y de la
`catala-metadata` congelada, nunca de una ejecución ni del módulo del Coder (`AGENTS.md` §5.2).
Fuentes únicas: `sources/isd_29_1987/2026/BOE-A-1987-28141.md` [ISD_29_1987],
`sources/r_isd_1629_1991/2026/BOE-A-1991-27678.md` [R_ISD_1629_1991] y
`sources/lgt_58_2003/2026/BOE-A-2003-23186.md` [LGT_58_2003]. La interfaz que se prueba es la
`catala-metadata` **recongelada por ADR 061 §1**, que cambia tres cosas respecto del congelado
anterior: (1) entra el hecho propio del art. 3.2, `recipient_is_legal_person`, que **no** se deduce del
reverso de `recipient_is_physical_person` (ADR 061 §1.1); (2) la enumeración
`IsdDonationTaxpayerKind` pasa de **tres** a **cuatro** valores, con `AcquirerNatureIndeterminate` para
la clase de adquirente que no es ni persona física ni persona jurídica, que es la clase que el texto
fijado **no resuelve** (ADR 061 §1.2); y (3) `obligation_to_pay_tax` deja de ser `boolean` y pasa a
`optional of boolean`, de modo que la ausencia de desenlace se declara `Absent` en vez de publicar un
`false` que afirmaría una no sujeción que el texto no dice.

El fichero deja **25 `#[test]`**: los 18 del contrato anterior, migrados al contrato nuevo sin cambiar
sus hechos salvo el que el recongelado añade, y 7 nuevos sobre el hecho propio del art. 3.2, sus
fronteras de importe y la clase que no tiene desenlace. Un único umbral (`$0`) y una única clase de
entrada declarada (`negative_money`); **los 25 aseveran el desenlace del sujeto** —clase, obligación y, en
su caso, base—, incluido el vértice que la primera pasada dejó escalado y que ADR 061 §1.5 resuelve
(caso 23).

## Texto fijado de los preceptos que se prueban

Artículo 5 (líneas 146-154), el sujeto pasivo:

```text
###### Artículo 5. Sujetos pasivos.

Estarán obligados al pago del Impuesto a título de contribuyentes, cuando sean personas físicas:

a) En las adquisiciones «mortis causa», los causahabientes.

b) En las donaciones y demás transmisiones lucrativas «inter vivos» equiparables, el donatario o el favorecido por ellas.

c) En los seguros sobre la vida, los beneficiarios.
```

Artículo 1 (línea 108), el objeto del tributo:

```text
El Impuesto sobre Sucesiones y Donaciones, de naturaleza directa y subjetiva, grava los incrementos patrimoniales obtenidos a título lucrativo por personas físicas, en los términos previstos en la presente Ley.
```

Artículo 4 (líneas 134-140), las presunciones de hecho imponible:

```text
###### Artículo 4. Presunciones de hechos imponibles.

1\. Se presumirá la existencia de una transmisión lucrativa cuando de los registros fiscales o de los datos que obren en la Administración resultare la disminución del patrimonio de una persona y simultáneamente o con posterioridad, pero siempre dentro del plazo de prescripción del artículo 25, el incremento patrimonial correspondiente en el cónyuge, descendientes, herederos o legatarios.

2\. En las adquisiciones a título oneroso realizadas por los ascendientes como representantes de los descendientes menores de edad, se presumirá la existencia de una transmisión lucrativa a favor de éstos por el valor de los bienes o derechos transmitidos, a menos que se pruebe la previa existencia de bienes o medios suficientes del menor para realizarla y su aplicación a este fin.

3\. Las presunciones a que se refieren los números anteriores se pondrán en conocimiento de los interesados para que puedan formular cuantas alegaciones y pruebas estimen convenientes a su derecho, antes de girar las liquidaciones correspondientes.
```

Artículo 3.2 (línea 130), el cierre del hecho imponible para las personas jurídicas:

```text
2\. Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por personas jurídicas, no están sujetos a este impuesto y se someterán al Impuesto sobre Sociedades.
```

El «número anterior» es el art. 3.1, cuyas letras a), b) y c) describen las tres adquisiciones
lucrativas; la letra b) es la donación de este *scope*. La no sujeción es, por tanto, **objetiva**: no
depende de cómo se haya calificado el hecho —ni de que concurra o no una presunción del art. 4—, sino de
quién es el adquirente.

Artículo 1 del Reglamento (líneas 117-121), las dos caras de esa frontera:

```text
###### Art. 1. Naturaleza y objeto.

1\. El Impuesto sobre Sucesiones y Donaciones, de naturaleza directa y subjetiva, grava los incrementos de patrimonio obtenidos a título lucrativo por personas físicas en los términos establecidos en la Ley 29/1987, de 18 de diciembre, y en este Reglamento.

2\. La obtención por las personas jurídicas de los incrementos de patrimonio a que se refiere este Impuesto no quedará sujeta al mismo y se someterá al Impuesto sobre Sociedades.
```

Artículo 2 del Reglamento (línea 125), que ciñe el incremento a una persona física:

```text
Es incremento de patrimonio sujeto al Impuesto sobre Sucesiones y Donaciones toda incorporación de bienes y derechos que se produzca en el patrimonio de una persona física cuando tenga su causa en la realización de alguno de los hechos imponibles configurados en la Ley y en este Reglamento como determinantes del nacimiento de la obligación tributaria.
```

Artículo 16.1.b) del Reglamento (línea 249), que repite el contribuyente de la donación:

```text
b) En las donaciones y demás transmisiones lucrativas «ínter vivos», el donatario o el favorecido por ellas, considerándose como tal al beneficiario del seguro de vida para caso de sobrevivencia del asegurado o al beneficiario del seguro individual, en el caso de fallecimiento del asegurado que sea persona distinta del contratante.
```

Artículo 35.4 de la Ley 58/2003 (línea 780), la tercera clase de adquirente:

```text
4\. Tendrán la consideración de obligados tributarios, en las leyes en que así se establezca, las herencias yacentes, comunidades de bienes y demás entidades que, carentes de personalidad jurídica, constituyan una unidad económica o un patrimonio separado susceptibles de imposición.
```

Artículo 25 (líneas 585-589), al que el art. 4.1 remite el plazo de prescripción:

```text
###### Artículo 25. Prescripción.

1\. La prescripción se aplicará de acuerdo con lo previsto en los artículos 64 y siguientes de la Ley General Tributaria.
```

Artículo 9.1.b) (línea 198), la base imponible de la donación a la que remite la presunción del
art. 4.1 cuando esta no fija importe:

```text
b) En las donaciones y demás transmisiones lucrativas ''inter vivos'' equiparables, el valor neto de los bienes y derechos adquiridos, entendiéndose como tal el valor de los bienes y derechos minorado por las cargas y deudas que fueren deducibles.
```

## Cómo se reparten los dos hechos del art. 3.2 y del art. 5

El contrato recibe **dos** hechos y no uno: `recipient_is_physical_person` (art. 5, párrafo primero, y
art. 1 de la Ley y art. 1.1 y 2 del Reglamento, que hablan de «personas físicas») y
`recipient_is_legal_person` (art. 3.2 de la Ley y art. 1.2 del Reglamento, que hablan de «personas
jurídicas»). No son complementarios: el art. 35.4 de la Ley 58/2003 nombra una tercera figura —«las
herencias yacentes, comunidades de bienes y demás entidades que, carentes de personalidad jurídica,
constituyan una unidad económica o un patrimonio separado»— que **no** es persona jurídica y que la ley
del impuesto no declara sujeto del tributo: el art. 35.4 solo las hace obligados tributarios «en las
leyes en que así se establezca». Con los dos hechos en falso no hay precepto que dé desenlace, y el
contrato lo declara (`AcquirerNatureIndeterminate` y `obligation_to_pay_tax = Absent`) en lugar de
inventar un contribuyente ni una no sujeción (ADR 061 §1.1 y §1.2).

## Reglas deducidas del texto (cada una con su caso)

| Regla | Deducción | Casos |
| :--- | :--- | :--- |
| R1 | Art. 5, párrafo primero y letra b) (`:148`, `:152`), leído con el art. 1 de la Ley (`:108`) y con los arts. 1.1 y 2 del Reglamento (`:119`, `:125`): el tributo grava los incrementos «obtenidos a título lucrativo por personas físicas» y obliga al pago «cuando sean personas físicas». Con el adquirente que es persona física, `obligation_to_pay_tax = Present content true`. | 1, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 |
| R2 | Art. 4.1: la presunción exige **dos** hechos, la disminución del patrimonio registrada por la Administración **y** el incremento correspondiente en cónyuge, descendientes, herederos o legatarios, «siempre dentro del plazo de prescripción del artículo 25». Faltando cualquiera de los dos no hay presunción. | 4, 5, 6, 7 |
| R3 | Art. 4.2: la presunción exige la adquisición onerosa del ascendiente como representante del descendiente menor de edad **y** que no se pruebe «la previa existencia de bienes o medios suficientes del menor para realizarla y su aplicación a este fin» (la excepción va en el propio precepto: «a menos que»). | 8, 9, 10 |
| R4 | `presumption_of_lucrative_transmission` es la disyunción de R2 y R3: el art. 4 numera dos presunciones autónomas del mismo hecho imponible. | 4, 8, 11 |
| R5 | `presumed_taxable_base`: de los dos números del art. 4 solo el segundo cuantifica la adquisición —«se presumirá la existencia de una transmisión lucrativa a favor de éstos por el valor de los bienes o derechos transmitidos» (`:138`)—, mientras que el primero presume «la existencia de una transmisión lucrativa» y no fija importe (`:136`); con la del art. 4.1 la base se determina por el art. 9.1.b) (`:198`), que es otra magnitud. Así: con la presunción del 4.2 sobre un adquirente **sujeto** (persona física), `Present` de ese valor; con la del 4.2 sobre un adquirente que el texto no sujeta —persona jurídica (art. 3.2) o ente del art. 35.4 de la LGT—, `Absent`: la condición
de la presunción es la presunción **y** que el perceptor sea persona física (ADR 061 §1.5, con el
art. 2 del Reglamento: `:125`); sin ninguna presunción **y con la del 4.1 sola**, `Absent` (`Absent` y no `$0`, porque un cero afirmaría una presunción de base nula, ADR 012 §4.2). | 3, 4, 8, 9, 10, 11, 14, 15, 16, 17, 19, 20, 21, 23, 25 |
| R6 | `taxpayer_kind`: primero manda la naturaleza del adquirente, porque el art. 3.2 cierra el hecho imponible antes de que el art. 5 designe contribuyente: con el hecho propio del art. 3.2 en verdadero la clase es `LegalEntityNotSubjectArticle3Two` (R8) y con los dos hechos en falso es `AcquirerNatureIndeterminate` (R9). Dentro de un adquirente persona física, el art. 4.2 presume la transmisión «a favor de éstos», es decir, del descendiente menor, y el art. 5.b) hace contribuyente al «favorecido por ellas»; por eso, cuando la presunción del 4.2 se cumple la clase es `MinorDescendantUnderArticle4Two`, y en otro caso la del donatario del art. 5.b), `DoneeOrFavouredParty`. | 1, 2, 3, 8, 9, 10, 11, 18, 22, 23, 24 |
| R7 | Art. 4.3: el trámite de audiencia se refiere a «las presunciones a que se refieren los números anteriores» y se publica en `presumption_duly_communicated`; no condiciona la obligación de pago. Como el deber recae sobre las presunciones, el `false` es el de la liquidación girada **habiendo** presunción y sin oír al interesado; sin presunción no hay trámite que cumplir ni incumplimiento que denunciar, y la salida es `true` aunque el llamador no haya declarado comunicación alguna. | 12, 13, 19, 22, 23 |
| R8 | Art. 3.2 (`:130`) y art. 1.2 del Reglamento (`:121`): «Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por personas jurídicas, no están sujetos a este impuesto y se someterán al Impuesto sobre Sociedades». Es una regla **objetiva sobre el adquirente** y su hecho es propio —`recipient_is_legal_person`, no el reverso de «persona física»—, no una presunción: con ese hecho en verdadero la clase es `LegalEntityNotSubjectArticle3Two` y `obligation_to_pay_tax = Present content false`, porque el incremento no está sujeto al impuesto y el art. 5.b) solo obliga «cuando sean personas físicas». Concurra o no una presunción del art. 4, y **aunque el llamador afirme también** el hecho de persona física (entrada contradictoria, caso 24), el art. 3.2 prevalece: la no sujeción del hecho imponible se antepone a la designación de contribuyente del art. 5. El hecho imponible del art. 3.1.b) y las presunciones del art. 4 quedan calificados y se publican igual: el art. 3.2 opera después, sobre la sujeción, y por eso `presumption_of_lucrative_transmission` no se apaga con la persona jurídica. | 2, 3, 18, 19, 20, 21, 24, 25 |
| R9 | Art. 35.4 de la Ley 58/2003 (`:780`) leído con los arts. 3.2 y 5 de la Ley y 1 y 2 del Reglamento: el precepto nombra solo a las **personas jurídicas**, el art. 5 y el art. 1.1 del Reglamento solo a las **personas físicas**, y a los entes sin personalidad jurídica el art. 35.4 los hace obligados «en las leyes en que así se establezca», sin que la ley del impuesto lo establezca. Con los dos hechos en falso y **sin** presunción del art. 4.2 no hay desenlace: `taxpayer_kind = AcquirerNatureIndeterminate` y `obligation_to_pay_tax = Absent`. No se publica `Present content false` porque ese `false` afirmaría la no sujeción del art. 3.2, que habla de personas jurídicas y no de estos entes; ni `Present content true`, que afirmaría un contribuyente que el art. 5 no nombra (ADR 061 §1.2). Vale igual —misma clase y mismo `Absent`— cuando a la vez se cumple la presunción del art. 4.2: la condición de esa presunción es la presunción **y** que el perceptor sea persona física (`:138`, «a favor de éstos»; `:119` y `:125` del Reglamento), así que el plus de la presunción no fabrica un contribuyente ni una base sobre un perceptor que el texto no sujeta (ADR 061 §1.5). | 22, 23 |

Los umbrales del ticket son un solo importe, `$0`, y la clase de entrada declarada es
`negative_money`. No hay edades, porcentajes, escalas, divisores, listas ni fechas en la
`catala-metadata` de este *scope*, así que las fronteras que se prueban son las del importe: `$0`,
`$0.01` (el punto superior de `$0`) y un importe negativo literal, en las dos ramas del importe —la del
adquirente sujeto (casos 14 a 17) y la del adquirente que no lo es (casos 19 a 21, 25)—.

## 1. Artículo 5 — quién es el contribuyente de la donación

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art5_Physical_Donee_No_Presumption:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art5_Physical_Donee_No_Presumption:
  # Art. 5, párrafo primero y letra b): «Estarán obligados al pago del Impuesto a título de
  # contribuyentes, cuando sean personas físicas: [...] b) En las donaciones [...] el donatario
  # o el favorecido por ellas». Donatario persona física y ningún dato del art. 4: no hay
  # presunción (R2 y R3 no se cumplen) y la base presumida no existe. Con el hecho de persona
  # física en verdadero y el del art. 3.2 en falso, `obligation_to_pay_tax = Present content true`
  # por R1.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.obligation_to_pay_tax = Present content true
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art5_Legal_Person_Donee:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art5_Legal_Person_Donee:
  # Art. 3.2: «Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por
  # personas jurídicas, no están sujetos a este impuesto y se someterán al Impuesto sobre
  # Sociedades» (:130), y art. 1.2 del Reglamento (:121). El adquirente es persona jurídica —el
  # hecho propio del precepto en verdadero— y no persona física, así que aquí los dos hechos no son
  # el reverso uno del otro sino la descripción correcta de un donatario que es sociedad. Las dos
  # salidas se aseveran juntas: `taxpayer_kind = LegalEntityNotSubjectArticle3Two` es la no sujeción
  # del art. 3.2 y `obligation_to_pay_tax = Present content false` es el requisito del art. 5.b)
  # —«cuando sean personas físicas»—, que ya está resuelto y no es una incógnita (R8; ADR 061 §1).
  # Publicar `DoneeOrFavouredParty` aquí sería afirmar un contribuyente que el texto no reconoce.
  definition result.recipient_is_physical_person equals false
  definition result.recipient_is_legal_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.taxpayer_kind = LegalEntityNotSubjectArticle3Two
  assertion result.obligation_to_pay_tax = Present content false
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art5_Legal_Person_Under_Article4Two:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art5_Legal_Person_Under_Article4Two:
  # Art. 3.2 frente al art. 4.2, con un adquirente que es persona jurídica (hecho propio del
  # art. 3.2 en verdadero, hecho de persona física en falso) y los hechos de la presunción
  # afirmados por el llamador. Las aserciones se deducen así:
  #
  # 1. `taxpayer_kind = LegalEntityNotSubjectArticle3Two` y
  #    `obligation_to_pay_tax = Present content false`. El art. 3.2 no es una presunción sino una
  #    regla objetiva sobre el adquirente: «los incrementos de patrimonio [...] obtenidos por
  #    personas jurídicas, no están sujetos a este impuesto» (:130). No hay contribuyente que
  #    publicar y por eso la clase es la tercera, no `DoneeOrFavouredParty` (R8).
  # 2. `presumption_of_lucrative_transmission = true`. La presunción del art. 4.2 califica el
  #    **hecho** —«se presumirá la existencia de una transmisión lucrativa [...] por el valor de
  #    los bienes o derechos transmitidos»— y el propio art. 3.2 la presupone al hablar de «los
  #    incrementos de patrimonio a que se refiere el número anterior»: primero existe el
  #    incremento lucrativo del art. 3.1.b) y después se declara que no está sujeto. La no
  #    sujeción opera sobre el sujeto, no borra la calificación del hecho.
  # 3. `presumed_taxable_base = Absent`. El art. 4.2 cuantifica la presunción «a favor de éstos»,
  #    es decir, de los descendientes menores —personas físicas—, y aquí el adquirente es una
  #    persona jurídica: el art. 3.2 declara que sus incrementos «no están sujetos» y no hay base que
  #    consumir (R5). Publicar `Present` daría al llamador un importe que liquidar sobre un
  #    patrimonio que la ley no grava; `Absent` no niega los hechos que el llamador afirma —la
  #    presunción se publica como hecho— sino que niega que exista un importe que liquidar.
  definition result.recipient_is_physical_person equals false
  definition result.recipient_is_legal_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $250,000.00
  assertion result.taxpayer_kind = LegalEntityNotSubjectArticle3Two
  assertion result.obligation_to_pay_tax = Present content false
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.presumed_taxable_base = Absent
```

## 2. Artículo 4.1 — disminución de patrimonio e incremento en el círculo de parientes

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_1_Applies:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_1_Applies:
  # Art. 4.1: «cuando de los registros fiscales o de los datos que obren en la Administración
  # resultare la disminución del patrimonio de una persona y simultáneamente o con
  # posterioridad, pero siempre dentro del plazo de prescripción del artículo 25, el incremento
  # patrimonial correspondiente en el cónyuge, descendientes, herederos o legatarios». Se dan los
  # dos hechos: hay presunción de transmisión lucrativa. Lo presumido es el título, no el sujeto
  # pasivo: el contribuyente sigue siendo el donatario o favorecido del art. 5.b) (ADR 012 §4.1).
  # La base presumida es `Absent` y no un importe: este apartado presume «la existencia de una
  # transmisión lucrativa» (`:136`) y no fija cuantía, y el único importe que el art. 4 cuantifica
  # es el del apartado 2, «por el valor de los bienes o derechos transmitidos» (`:138`), que es el
  # del supuesto del ascendiente representante del menor y no el de este. Trasladar aquí el valor
  # de `transferred_assets_and_rights_value` —100.000,00, que el llamador entrega como valor de lo
  # transmitido— sería convertir el importe del 4.2 en el del 4.1. Con esta presunción la base
  # imponible se determina por el art. 9.1.b) (`:198`), «el valor neto de los bienes y derechos
  # adquiridos [...] minorado por las cargas y deudas que fueren deducibles», que es otra magnitud
  # y no la publica este *scope* (R5; ADR 031 §1.1).
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.presumed_taxable_base = Absent
  assertion result.obligation_to_pay_tax = Present content true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_1_Outside_Prescription:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_1_Outside_Prescription:
  # Art. 4.1: el incremento del pariente solo sirve si llega «siempre dentro del plazo de
  # prescripción del artículo 25». Fuera de ese plazo no hay presunción: la conjunción del
  # precepto falla por el segundo hecho.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  assertion result.obligation_to_pay_tax = Present content true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_1_No_Decrease_Recorded:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_1_No_Decrease_Recorded:
  # Art. 4.1: la primera mitad de la conjunción es que «resultare la disminución del patrimonio
  # de una persona»; sin ese dato administrativo no se presume nada aunque haya incremento en el
  # pariente. La fuente del hecho es el registro de la Administración y no la declaración.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  # Falta la presunción, no la donación: el donatario sigue siendo persona física y el art. 5.b)
  # le obliga al pago de la donación declarada del art. 3.1.b).
  assertion result.obligation_to_pay_tax = Present content true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_1_Neither:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_1_Neither:
  # Art. 4.1 sin ninguno de sus dos hechos: caso base de la conjunción, que es la donación
  # declarada del art. 3.1.b) y no la presunta. Los hechos de la naturaleza del adquirente son
  # los mismos que en el primer caso del art. 5, así que la obligación de pago y la clase tienen
  # que salir iguales: es el control de que la falta de presunción no altera al contribuyente del
  # art. 5.b).
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.obligation_to_pay_tax = Present content true
```

## 3. Artículo 4.2 — adquisición onerosa del ascendiente en nombre del menor

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_2_Applies:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_2_Applies:
  # Art. 4.2: «En las adquisiciones a título oneroso realizadas por los ascendientes como
  # representantes de los descendientes menores de edad, se presumirá la existencia de una
  # transmisión lucrativa a favor de éstos por el valor de los bienes o derechos transmitidos».
  # Se cumple el supuesto y no se ha probado la excepción: hay presunción, la base presumida es
  # el valor transmitido (250.000,00, tal cual lo entrega el llamador: el precepto no manda
  # operación alguna sobre él) y la clase es la del descendiente menor, «a favor de éstos», que es
  # persona física (R5, R6).
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $250,000.00
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.taxpayer_kind = MinorDescendantUnderArticle4Two
  assertion result.presumed_taxable_base = Present content $250,000.00
  assertion result.obligation_to_pay_tax = Present content true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_2_Rebutted_By_Minor_Means:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_2_Rebutted_By_Minor_Means:
  # Art. 4.2, excepción del propio precepto: «a menos que se pruebe la previa existencia de
  # bienes o medios suficientes del menor para realizarla y su aplicación a este fin». Probada
  # la excepción no hay presunción y no hay base presumida; la clase vuelve a la del art. 5.b).
  #
  # Este caso no aseveraba `obligation_to_pay_tax` con el contrato anterior —`boolean`— porque
  # aquel vértice se dejaba al llamador (ADR 031 §1.4.2). Con el tipo `optional of boolean` la
  # duda que ese silencio protegía ya tiene salida propia: `Absent` está reservado a la clase que
  # no tiene desenlace (R9), y aquí el adquirente **sí** es persona física. Rebatida la presunción
  # lo que falta es el hecho presunto, no la calificación de la entrega, que el llamador ya trajo
  # como donación (ADR 012 §1 y §4); el art. 5.b) obliga al donatario o favorecido «cuando sean
  # personas físicas» y la salida es `Present content true`, el mismo valor de verdad que el caso
  # argumentaba por R1.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals true
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $250,000.00
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.presumed_taxable_base = Absent
  assertion result.obligation_to_pay_tax = Present content true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_2_Not_Onerous_Acquisition:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_2_Not_Onerous_Acquisition:
  # Art. 4.2: el supuesto exige una «adquisición a título oneroso» del ascendiente que actúe
  # «como representante» de un descendiente menor de edad. Sin ese supuesto la excepción del
  # menor no tiene nada que rebatir y no se presume transmisión lucrativa. El adquirente es
  # persona física, así que la obligación del art. 5.b) sí está resuelta: `Present content true`.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $250,000.00
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.obligation_to_pay_tax = Present content true
```

## 4. Concurrencia de las dos presunciones — la del 4.2 prevalece en la clase

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Both_Presumptions:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Both_Presumptions:
  # Los dos apartados del art. 4 pueden cumplirse a la vez: el 4.1 presume la existencia de la
  # transmisión lucrativa y el 4.2 la presume, además, «a favor» del descendiente menor por el
  # valor de lo transmitido. Como el 4.2 nombra al favorecido y el art. 5.b) hace contribuyente
  # al favorecido, la clase es la del menor y la base es el valor del apartado 2, que es el único
  # importe que la ley cuantifica.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $250,000.00
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.taxpayer_kind = MinorDescendantUnderArticle4Two
  assertion result.presumed_taxable_base = Present content $250,000.00
  assertion result.obligation_to_pay_tax = Present content true
```

## 5. Artículo 4.3 — publicidad de la presunción antes de girar la liquidación

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_3_Communicated:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_3_Communicated:
  # Art. 4.3: «Las presunciones [...] se pondrán en conocimiento de los interesados para que
  # puedan formular cuantas alegaciones y pruebas estimen convenientes a su derecho, antes de
  # girar las liquidaciones correspondientes». Hay presunción y el trámite se ha cumplido: la
  # salida lo refleja.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.presumption_duly_communicated = true
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.obligation_to_pay_tax = Present content true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_3_Not_Communicated:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_3_Not_Communicated:
  # Art. 4.3 es un trámite y no un supuesto del tributo (ADR 012 §4.4): la liquidación girada sin
  # oír al interesado queda denunciada en `presumption_duly_communicated`, pero la presunción y la
  # obligación de pago se mantienen. Es el llamador quien rechaza la liquidación con ese dato.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.presumption_duly_communicated = false
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.obligation_to_pay_tax = Present content true
```

## 6. El importe presumido — frontera en $0, un céntimo y el signo negativo

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Value_Zero:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Value_Zero:
  # Umbral $0: la presunción del art. 4.2 se cumple y el valor transmitido es cero. El precepto
  # cuantifica la presunción «por el valor de los bienes o derechos transmitidos», así que la
  # base presumida es 0,00 y no `Absent`: la presunción existe, lo que vale cero es lo
  # transmitido (ADR 012 §4.2, que reserva `Absent` para la ausencia de presunción). Es el
  # contraste con el caso 25, donde el mismo importe sobre un adquirente del art. 3.2 no publica
  # base.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $0
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.presumed_taxable_base = Present content $0
  assertion result.obligation_to_pay_tax = Present content true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Value_One_Cent:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Value_One_Cent:
  # Umbral $0, punto superior: un céntimo. El importe de la presunción no se redondea ni se
  # acota (ADR 003 §3.d y §4.1): se publica el valor recibido tal cual.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $0.01
  assertion result.presumed_taxable_base = Present content $0.01
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.obligation_to_pay_tax = Present content true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Value_Negative:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Value_Negative:
  # `negative_money`. Auto de instrucción: un valor negativo de los bienes transmitidos. El
  # art. 4.2 no acota el importe a $0 —fija la presunción «por el valor de los bienes o derechos
  # transmitidos»— y ADR 003 §4.1 prohíbe recortar donde la ley no lo manda: el signo se conserva
  # y se ve, porque un valor negativo es un dato fuera de dominio del llamador (ADR 003 §4.4) y
  # enmascararlo ocultaría el error. La presunción, en cambio, no depende del signo.
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals -$1,000.00
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.presumed_taxable_base = Present content -$1,000.00
  assertion result.obligation_to_pay_tax = Present content true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Value_Zero_Without_Presumption:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Value_Zero_Without_Presumption:
  # La otra mitad de la frontera $0: con el importe a cero pero sin presunción, la base presumida
  # es `Absent` y no `Present content $0` (ADR 012 §4.2). Es la pareja del caso del umbral y lo
  # que distingue «no hay presunción» de «la presunción vale cero».
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  assertion result.obligation_to_pay_tax = Present content true
```

## 7. Art. 3.2 aislado de la presunción — la no sujeción no depende del art. 4

La regla R8 se prueba también en el vértice en que **no hay ninguna presunción** y el adquirente sigue
siendo persona jurídica: los hechos del art. 4.2 están afirmados pero rebatidos por la prueba del menor
(«a menos que se pruebe la previa existencia de bienes o medios suficientes del menor para realizarla y
su aplicación a este fin»). Ahí no hay presunción que publicar, así que no hay ninguna lectura en
disputa: la única salida posible es la del art. 3.2, y el caso comprueba que la no sujeción **no** se
apoya en la presunción ni en la base.

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art3_2_Legal_Person_Rebuttal_No_Presumption:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art3_2_Legal_Person_Rebuttal_No_Presumption:
  # Art. 4.2 rebatido (el menor tenía medios propios y los aplicó): no se presume nada, de modo que
  # `presumption_of_lucrative_transmission = false` y no hay base presumida (`Absent`, ADR 012
  # §4.2). Con el hecho propio del art. 3.2 en verdadero, el art. 3.2 (:130) cierra el hecho
  # imponible: `taxpayer_kind = LegalEntityNotSubjectArticle3Two` y `obligation_to_pay_tax =
  # Present content false` por el art. 5.b) (R8). Es el control de que la tercera clase no es un
  # sinónimo de «hay presunción del art. 4.2»: se publica porque el adquirente es persona jurídica,
  # y con la presunción rebatida el resultado del sujeto no cambia.
  definition result.recipient_is_physical_person equals false
  definition result.recipient_is_legal_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals true
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $250,000.00
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  assertion result.taxpayer_kind = LegalEntityNotSubjectArticle3Two
  assertion result.obligation_to_pay_tax = Present content false
```

## 8. El hecho propio del art. 3.2 y sus fronteras de importe

El art. 3.2 es un hecho propio y no el reverso del art. 5: lo que decide la clase de estos casos es
`recipient_is_legal_person` en verdadero, y el importe transmitido no puede reabrir una base sobre un
incremento que la ley declara no sujeto. Los tres casos recorren las fronteras del único umbral del
ticket ($0, $0.01 y el importe negativo) en esa rama.

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art3_2_Own_Fact_Value_Zero:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art3_2_Own_Fact_Value_Zero:
  # Frontera $0 en la rama del art. 3.2: adquirente persona jurídica (hecho propio en verdadero,
  # hecho de persona física en falso), sin ningún dato del art. 4 y con el valor transmitido a
  # cero. La clase es `LegalEntityNotSubjectArticle3Two` por R8 y la obligación es
  # `Present content false`, que es un desenlace acreditado —los incrementos «no están sujetos» y el
  # art. 5.b) solo obliga «cuando sean personas físicas»—, no la ausencia de desenlace de R9. No
  # hay presunción (`false`) ni base presumida (`Absent`): el art. 4 no ha dicho nada y el importe
  # de lo transmitido no es la base de este *scope* (R5).
  #
  # `presumption_duly_communicated = true` aunque el llamador no haya declarado comunicación
  # alguna: el deber del art. 4.3 recae sobre «las presunciones a que se refieren los números
  # anteriores», y sin presunción no hay trámite que cumplir ni incumplimiento que denunciar. El
  # `false` de este campo queda reservado a la liquidación girada **habiendo** presunción y sin
  # oír al interesado (caso 13), que es el vicio que el art. 4.3 prohíbe (R7).
  definition result.recipient_is_physical_person equals false
  definition result.recipient_is_legal_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0
  assertion result.taxpayer_kind = LegalEntityNotSubjectArticle3Two
  assertion result.obligation_to_pay_tax = Present content false
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  assertion result.presumption_duly_communicated = true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art3_2_Own_Fact_Value_One_Cent:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art3_2_Own_Fact_Value_One_Cent:
  # Punto superior de la frontera en la misma rama: un céntimo. El resultado no cambia respecto del
  # caso anterior, y ese es el contenido de la aserción: la no sujeción del art. 3.2 depende del
  # hecho del adquirente y no del importe, de modo que ni un céntimo convierte la rama en sujeta ni
  # hace aparecer una base presumida donde el art. 4 no ha presumido nada (R5, R8).
  definition result.recipient_is_physical_person equals false
  definition result.recipient_is_legal_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0.01
  assertion result.taxpayer_kind = LegalEntityNotSubjectArticle3Two
  assertion result.obligation_to_pay_tax = Present content false
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art3_2_Own_Fact_Value_Negative:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art3_2_Own_Fact_Value_Negative:
  # `negative_money` en la rama del art. 3.2: un valor transmitido negativo no rescata la base ni
  # cambia la clase. La no sujeción del art. 3.2 es una regla sobre el adquirente (:130) y el signo
  # del importe es del llamador; el *scope* no tiene base que publicar porque el art. 4 no presume
  # aquí nada (R5) y porque el incremento no está sujeto (R8). El signo se conserva en la entrada
  # sin recortarlo (ADR 003 §4.1 y §4.4), que es todo lo que el texto permite decir de él.
  definition result.recipient_is_physical_person equals false
  definition result.recipient_is_legal_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals -$1,000.00
  assertion result.taxpayer_kind = LegalEntityNotSubjectArticle3Two
  assertion result.obligation_to_pay_tax = Present content false
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
```

## 9. El ente sin personalidad jurídica — art. 35.4 de la Ley 58/2003

Con los **dos** hechos en falso no hay art. 5.b) —que habla de personas físicas— ni art. 3.2 —que habla
de personas jurídicas—: el art. 35.4 de la Ley General Tributaria (`:780`) nombra a «las herencias
yacentes, comunidades de bienes y demás entidades que, carentes de personalidad jurídica, constituyan
una unidad económica o un patrimonio separado susceptibles de imposición» y solo las hace obligados
tributarios «en las leyes en que así se establezca», sin que la ley del impuesto lo establezca. El
texto no da desenlace y el contrato no lo inventa: `AcquirerNatureIndeterminate` con
`obligation_to_pay_tax = Absent` (R9, ADR 061 §1.2).

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Acquirer_Nature_Indeterminate_No_Presumption:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Acquirer_Nature_Indeterminate_No_Presumption:
  # Comunidad de bienes (dato sintético de clase): no es persona física y no es persona jurídica.
  # Los dos hechos en falso. `taxpayer_kind = AcquirerNatureIndeterminate` y
  # `obligation_to_pay_tax = Absent`: el texto no resuelve si hay obligación, y publicar
  # `Present content false` afirmaría la no sujeción del art. 3.2 —que se refiere a personas
  # jurídicas— mientras que `Present content true` afirmaría un contribuyente que el art. 5 no
  # nombra (R9). Sin datos del art. 4 tampoco hay presunción ni base, y el deber de audiencia del
  # art. 4.3 no llega a nacer: sin presunción no hay trámite que cumplir, así que
  # `presumption_duly_communicated = true` —no hay incumplimiento que denunciar— aunque el
  # llamador no haya declarado comunicación alguna (R7; el `false` es el del caso 13).
  definition result.recipient_is_physical_person equals false
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.taxpayer_kind = AcquirerNatureIndeterminate
  assertion result.obligation_to_pay_tax = Absent
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  assertion result.presumption_duly_communicated = true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Acquirer_Nature_Indeterminate_Under_Article4Two:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Acquirer_Nature_Indeterminate_Under_Article4Two:
  # Herencia yacente (dato sintético de clase) con los hechos del art. 4.2 afirmados y la excepción
  # del menor sin probar. La presunción del art. 4.2 es una regla sobre el **hecho** —«se presumirá
  # la existencia de una transmisión lucrativa [...] por el valor de los bienes o derechos
  # transmitidos»— y se publica tal cual: `true`; y, habiendo presunción, el trámite del art. 4.3 sí
  # es exigible, así que `presumption_duly_communicated` reproduce el `true` del llamador (R7).
  #
  # Desenlace del sujeto, resuelto por ADR 061 §1.5 (la duda de la primera pasada queda cerrada):
  # `AcquirerNatureIndeterminate`, `obligation_to_pay_tax = Absent` y `presumed_taxable_base =
  # Absent`. La condición de la presunción del art. 4.2 es la presunción **y** que el perceptor sea
  # persona física, y lo dicen los tres textos: el propio art. 4.2 presume la transmisión «a favor de
  # éstos» (`:138`) —los descendientes menores de edad, y un menor es persona física—; el art. 1.1
  # del Reglamento (`:119`) ciñe el tributo a los incrementos «obtenidos a título lucrativo por
  # personas físicas»; y el art. 2 del Reglamento (`:125`) define el incremento sujeto como «toda
  # incorporación de bienes y derechos que se produzca en el patrimonio de una persona física». Una
  # base presumida solo puede cuantificar un incremento **sujeto**: con un perceptor que no es
  # persona física no hay tal incremento que cuantificar y la base es `Absent`, exactamente igual que
  # en la rama del art. 3.2 (casos 3 y 25) y por la misma razón. La clase va por los hechos de
  # naturaleza del adquirente, que aquí están los dos en falso (ente del art. 35.4 de la LGT), así
  # que es `AcquirerNatureIndeterminate`; y la obligación es la del art. 5.b) sin desenlace
  # acreditado, `Absent` (R9). Un llamador que afirme la presunción del art. 4.2 sobre un perceptor
  # que no es persona física se contradice en sus hechos: la presunción se publica como hecho y el
  # desenlace del sujeto queda en la clase que el texto resuelve para esa naturaleza de perceptor.
  definition result.recipient_is_physical_person equals false
  definition result.recipient_is_legal_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $250,000.00
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.taxpayer_kind = AcquirerNatureIndeterminate
  assertion result.obligation_to_pay_tax = Absent
  assertion result.presumed_taxable_base = Absent
  assertion result.presumption_duly_communicated = true
```

## 10. Los dos hechos contradictorios — el art. 3.2 prevalece

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Recipient_Both_Natures:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Recipient_Both_Natures:
  # Entrada contradictoria: el llamador afirma a la vez que el adquirente es persona física y que es
  # persona jurídica. Ningún precepto puede cumplirse entero en ese vértice, así que la aserción se
  # deduce del orden de los preceptos: el art. 3.2 no designa contribuyente, **cierra el hecho
  # imponible** —«Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por
  # personas jurídicas, no están sujetos a este impuesto» (:130)—, mientras que el art. 5 opera
  # después, sobre un hecho ya sujeto, y solo «cuando sean personas físicas». Con el hecho propio
  # del art. 3.2 en verdadero la clase es `LegalEntityNotSubjectArticle3Two` y
  # `obligation_to_pay_tax = Present content false`: la no sujeción se antepone a la designación de
  # contribuyente (R8). El caso no oculta los hechos —los dos quedan declarados— pero tampoco
  # inventa un desenlace intermedio: `AcquirerNatureIndeterminate` y `Absent` están reservados a los
  # entes del art. 35.4 de la LGT, que no son persona jurídica (R9).
  definition result.recipient_is_physical_person equals true
  definition result.recipient_is_legal_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.taxpayer_kind = LegalEntityNotSubjectArticle3Two
  assertion result.obligation_to_pay_tax = Present content false
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
```

## 11. Persona jurídica frente a la presunción del art. 4.2, con el importe en $0

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art3_2_Under_Article4Two_Value_Zero:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art3_2_Under_Article4Two_Value_Zero:
  # El mismo vértice que el caso 3 —persona jurídica con la presunción del art. 4.2 cumplida— pero
  # con el valor transmitido en la frontera $0, para separar dos cosas que se confunden: la
  # presunción existe y se publica (`true`), y aun así no hay base, porque el adquirente es una
  # persona jurídica y el art. 3.2 declara el incremento no sujeto (R5, R8). Compárese con el caso
  # 14, donde los mismos hechos del art. 4.2 y el mismo importe sobre un adquirente persona física
  # publican `Present content $0`: la diferencia no está en el importe sino en el hecho del
  # adquirente, que es lo que el art. 3.2 añade al contrato (ADR 061 §1.1).
  definition result.recipient_is_physical_person equals false
  definition result.recipient_is_legal_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $0
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.taxpayer_kind = LegalEntityNotSubjectArticle3Two
  assertion result.obligation_to_pay_tax = Present content false
  assertion result.presumed_taxable_base = Absent
  assertion result.presumption_duly_communicated = true
```

## Cobertura y límites de este fichero

- **Frontera del único umbral (`$0`):** el importe cero, el céntimo (`$0.01`) y el cero sin
  presunción se prueban en la rama del adquirente sujeto (casos 14, 15 y 17) y otra vez en la del
  art. 3.2 (casos 19, 20 y 25), que es la pareja que separa la presunción que vale cero de la
  ausencia de base consumible porque el art. 3.2 no sujeta el incremento. El punto inferior del
  umbral es un importe negativo, que se
  prueba además por la clase `negative_money` en las dos ramas (casos 16 y 21).
- **Clases de entrada:** `negative_money` declarada y con evidencia literal (`-$1,000.00` en los casos
  16 y 21). Las clases `zero_divisor`, `empty_and_singleton_list` y `boundary_dates` no se declaran en
  el ticket y no tendrían sujeto en esta `catala-metadata`: el *scope* no tiene divisores, ni listas,
  ni fechas.
- **Las dos entradas de naturaleza del adquirente:** se declaran siempre las dos, nunca una sola, y
  nunca como espejo la una de la otra. Casos con `true`/`false` (persona física): 1, 4, 5, 6, 7, 8, 9,
  10, 11, 12, 13, 14, 15, 16, 17. Casos con `false`/`true` (persona jurídica, art. 3.2): 2, 3, 18, 19,
  20, 21, 25. Casos con `false`/`false` (entes del art. 35.4 de la LGT): 22, 23. Caso con `true`/`true`
  (entrada contradictoria): 24.
- **Escala del impuesto y «cuota íntegra» del BOE:** fuera de este ticket. La tarifa estatal y sus
  coeficientes son el objeto de los módulos `Isd_state_tariff_and_tax` de la misma oleada, y el art. 4
  no contiene tramos. Duplicarlos aquí rompería el contrato de un artículo por ticket
  (`AGENTS.md` §5.3).
- **Artículo 25:** el plazo de prescripción se remite a los «artículos 64 y siguientes de la Ley
  General Tributaria», la Ley 58/2003 fijada en `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`; su
  cómputo es de la capa LGT y entra ya valorado en `related_party_wealth_increase_within_prescription`
  (ADR 012 §4.5), y por eso el único caso que se prueba es su ausencia (caso 5).
- **`presumed_taxable_base`:** `Present` solo en la rama del art. 4.2 sobre un adquirente persona
  física (casos 8, 11, 14, 15 y 16, con la frontera de `$0`, `$0.01` y el negativo) y `Absent` en
  todas las demás, incluidas la del art. 4.1 sola («Applies», caso 4), que presume el título sin fijar
  cuantía (`:136` frente a `:138`) y deja la base al art. 9.1.b) (`:198`), y las de los adquirentes que
  el texto no sujeta (casos 3 y 25, persona jurídica; casos 22 y 23, ente del art. 35.4 de la LGT).
- **`presumption_duly_communicated`:** `false` solo en el caso 13, que es la liquidación girada
  habiendo presunción y sin ponerla en conocimiento del interesado; `true` en el caso 12 y en los tres
  casos en que el llamador no declara comunicación pero tampoco hay presunción que comunicar (19, 22 y
  23), porque el deber del art. 4.3 recae sobre «las presunciones» y sin presunción no hay
  incumplimiento que denunciar (R7).
- **`obligation_to_pay_tax`, ahora `optional of boolean`, con sus tres desenlaces:** `Present content
  true` en los quince casos de adquirente persona física (1, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15,
  16, 17) por R1; `Present content false` en los ocho casos de persona jurídica (2, 3, 18, 19, 20, 21,
  24, 25) por R8, que es la no sujeción del art. 3.2 y no una incógnita; y `Absent` en el caso 22 (ente
  sin personalidad jurídica, art. 35.4 de la LGT) por R9, que es la rama en que el texto fijado no da
  desenlace, y en el caso 23 (los dos hechos de naturaleza en falso **con** la presunción del art. 4.2
  cumplida) por la misma R9, tal como la resuelve ADR 061 §1.5. Se asevera en los veinticinco casos: con
  el tipo `optional of
  boolean` el vértice que el contrato anterior dejaba sin aseverar por prudencia (el de la presunción
  del art. 4.2 rebatida con adquirente persona física, caso 9) sí tiene valor deducible, y el silencio
  se reserva al `Absent` de R9.
- **Enumeración de cuatro valores (ADR 061 §1 y §1.5):** `taxpayer_kind` se asevera en 18 de los 25
  casos: `DoneeOrFavouredParty` (casos 1, 4, 7, 9, 10 y 12), `MinorDescendantUnderArticle4Two` (casos 8
  y 11), `LegalEntityNotSubjectArticle3Two` (casos 2, 3, 18, 19, 20, 21, 24 y 25) y
  `AcquirerNatureIndeterminate` (casos 22 y 23); los otros siete casos (5, 6, 13, 14, 15, 16 y 17)
  fijan la presunción, la base o la obligación sin repetir la clase, y ninguno de ellos deja sin cubrir
  un constructor. Los cuatro constructores quedan cubiertos; el tercero se prueba con la presunción del
  art. 4.2 publicada como hecho (casos 3 y 25) y sin ella (casos 2, 18, 19, 20, 21), y el cuarto en los
  dos vértices del art. 4 —sin presunción (caso 22) y con la del 4.2 cumplida (caso 23)—. El caso 23
  era la duda que la primera pasada escaló; ADR 061 §1.5 la resuelve: la presunción del art. 4.2 exige
  además que el perceptor sea persona física (`:138`, `:119`, `:125`), de modo que la clase sigue a la
  naturaleza del adquirente y la base no se publica sobre un perceptor no sujeto.
- **Límites de la lectura:** el fichero no asevera ninguna magnitud de la escala, ni el devengo, ni la
  cuota; y no publica un importe de base sobre un adquirente que el texto no sujeta, porque eso sería
  convertir la no sujeción (art. 3.2) o la falta de desenlace (art. 35.4 de la LGT) en una donación
  gravada por defecto.
