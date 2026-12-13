> Module Iva_retail_surcharge_subjection

# W4-IVR-06 — Recargo de equivalencia: operaciones sujetas, supuestos de no aplicación y base imponible

El módulo cubre los arts. 156, 157 y 160 de la Ley 37/1992 —las operaciones en que se exige el
recargo de equivalencia, los cuatro supuestos en que no se aplica y la regla de que su base
imponible es la misma que la del Impuesto— y publica las dos únicas consecuencias que estos
preceptos deciden: si el recargo se exige en la operación (art. 156 con las excepciones del
art. 157) y con qué base se exige (art. 160). No calcula ninguna cuota ni ningún tipo: el tipo del
recargo es del art. 161 (`W4-IVR-07`) y la base imponible del Impuesto, del núcleo del IVA
(`W4-IVA-*`), que este régimen recibe del llamador y no reconstruye.

Texto literal copiado sin modificar de `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (norma
`LIVA_37_1992` del `sources/MANIFEST.json`, `BOE-A-1992-28740`, commit
`0867881142a53c353d9a33b19995bfa3eec1d349`, SHA-256
`3bdbda4a0303edf10f8a9c4d5d6288fafacbe1deeef64412e1995d7bfc7b3b10`, líneas 5573 a 5609): los
arts. 156, 157, 158 y 160. El art. 158 entra solo como prosa —el obligado al pago es una
consecuencia de sujeto, no de cuantía— y su texto se transcribe completo porque es el que identifica
al obligado en cada una de las operaciones del art. 156.

El art. 59.2 del Reglamento (norma `RIVA_1624_1992`, `BOE-A-1992-28925`, commit
`4e90a689cede4a4fd9acced448678cc731698503`) entra **solo** como la enumeración congelada
`IvaRetailSurchargeExcludedProductClass`, que transcribe sus quince variantes: el bloque del
`source_lines` del ticket que lo contiene está marcado como redacción posterior a 2026 y excluido,
así que no se copia aquí ni se parafrasea. Las excepciones de la letra 5.ª —bañado o chapado de
espesor inferior a 35 micras y damasquinados— y de la letra 6.ª —bolsos, carteras y prendas de
retales o de pieles corrientes o de imitación— son hechos del llamador que deciden la variante de la
enumeración.

Decisiones de modelado que el texto legal no cierra y que se aplican aquí:

1. **La sujeción exige las dos condiciones del art. 156 y no depende de la clase de operación.** El
   párrafo primero pide operaciones «que estén sujetas y no exentas del Impuesto sobre el Valor
   Añadido» y los números 2.º y 3.º remiten expresamente al adquirente del número 1.º («los
   comerciantes a que se refiere el número anterior», «los citados comerciantes»), así que las
   cuatro variantes de `IvaRetailSurchargeOperationClass` comparten la misma condición subjetiva:
   `operation_class` tipifica cuál de los tres números del precepto se realiza y no modula el
   resultado. Los hechos que sí lo deciden entran del llamador: la sujeción sin exención del
   Impuesto y la condición del adquirente. `clerk typecheck` avisa de que el campo no contribuye a
   ninguna salida y el aviso es deliberado: la spec congelada lo declara, el llamador tiene que
   darlo para tipificar la operación y su consecuencia —el obligado al pago— es la del art. 158, no
   una cuantía. Convertirlo en una condición constante o en un `match` de cuatro ramas idénticas
   sería código de relleno sin precepto detrás.
2. **Los cuatro supuestos del art. 157 se modelan con `label`/`exception` encadenadas en el orden de
   los números del precepto (AGENTS.md §1.2).** Cada uno deja `surcharge_applies` en `false` y la
   regla general del art. 156 queda como la primera de la cadena; no hay ninguna condición negativa
   que silencie el solapamiento de los cuatro supuestos entre sí.
3. **El número 4.º del art. 157 se apoya en el número 3.º.** «Las operaciones del número anterior
   relativas a artículos excluidos» limita la exclusión a las entregas, adquisiciones
   intracomunitarias e importaciones que no son objeto de comercio por el adquirente; el contrato
   congelado da una sola entrada para la lista —`excluded_product_class`— y una sola para el hecho
   del número 3.º, de modo que el llamador marca la clase del artículo excluido solo cuando concurre
   el supuesto del número 3.º. `Absent` significa que el artículo no está en la lista y por tanto que
   el recargo no decae por esta causa.
4. **La base imponible se recibe y no se reconstruye (art. 160; ADR 015 §6).** «La base imponible del
   recargo de equivalencia será la misma que resulte para el Impuesto sobre el Valor Añadido»: la
   base del IVA es del núcleo y aquí entra como importe legal del llamador. Sumarle o restarle
   componentes sería inventar una base distinta de la legal, y recalcular el art. 78 duplicaría el
   núcleo y crearía dos fuentes para el mismo número.
5. **No hay suelo `$0` en la base y el signo se conserva (ADR 023 §2).** El art. 160 no acota el
   resultado ni lo declara importe no negativo, así que una base negativa —un dato fuera del dominio
   de los arts. 78 y 79— se publica negativa y el signo se ve. El suelo de ADR 003 §4.1 alcanza a
   las deducciones en cuota, y aquí no hay ninguna.
6. **`surcharge_taxable_base` es `$0.00` cuando el recargo no se exige.** Sin recargo no hay base del
   recargo: publicar la base del Impuesto afirmaría una magnitud que el régimen especial no llega a
   gravar del mismo modo que `Iva_tax_rate` publica un tipo del `0 %` en las operaciones no sujetas
   (decisión 4 de ese módulo).
7. **Ni redondeo ni divisores.** El módulo no multiplica ni divide ningún importe: los dos valores en
   `money` son la base legal recibida y el `$0.00` de la no sujeción, así que la regla de redondeo
   único (ADR 003 §3.d) no tiene cadena que ordenar y la de los divisores a salvo de cero tampoco se
   activa. La cuota del recargo, con el tipo del art. 161, es del ticket `W4-IVR-07`.
8. **El art. 158 no tiene campo propio.** Los obligados al pago son el sujeto pasivo que efectúa la
   entrega sujeta y el propio comerciante en las adquisiciones intracomunitarias, importaciones e
   inversiones del sujeto pasivo del art. 84.uno.2.º; la consecuencia es de sujeto y no de cuantía,
   y queda documentada en esta nota como fija el backlog del ticket.

## Artículo 156. Recargo de equivalencia.

El recargo de equivalencia se exigirá en las siguientes operaciones que estén sujetas y no exentas del Impuesto sobre el Valor Añadido:

1.º Las entregas de bienes muebles o semovientes que los empresarios efectúen a comerciantes minoristas que no sean sociedades mercantiles.

2.º Las adquisiciones intracomunitarias o importaciones de bienes realizadas por los comerciantes a que se refiere el número anterior.

3.º Las adquisiciones de bienes realizadas por los citados comerciantes a que se refiere el artículo 84, apartado uno, número 2.º de esta Ley.

## Artículo 157. Supuestos de no aplicación del recargo de equivalencia.

Se exceptúan de lo dispuesto en el artículo anterior las siguientes operaciones:

1.º Las entregas efectuadas a comerciantes que acrediten, en la forma que reglamentariamente se determine, no estar sometidos al régimen especial del recargo de equivalencia.

2.º Las entregas efectuadas por los sujetos pasivos acogidos al régimen especial de la agricultura, ganadería y pesca con sujeción a las normas que regulan dicho régimen especial.

3.º Las entregas, adquisiciones intracomunitarias e importaciones de bienes de cualquier naturaleza que no sean objeto de comercio por el adquirente.

4.º Las operaciones del número anterior relativas a artículos excluidos de la aplicación del régimen especial del recargo de equivalencia.

## Artículo 158. Sujetos pasivos del recargo de equivalencia.

Estarán obligados al pago del recargo de equivalencia:

1.º Los sujetos pasivos del impuesto que efectúen las entregas sometidas al mismo.

2.º Los propios comerciantes sometidos a este régimen especial en las adquisiciones intracomunitarias de bienes e importaciones que efectúen, así como en los supuestos contemplados en el artículo 84, apartado uno, número 2.º de esta Ley.

## Artículo 160. Base imponible.

La base imponible del recargo de equivalencia será la misma que resulte para el Impuesto sobre el Valor Añadido.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner (`docs/wave4_backlog/iva_regimenes.json`, ticket
`W4-IVR-06`, huella `61753bed24e245d20e40698d507da7cde9f42a89beeac51b39cec88b1148db96`) fija las
dos enumeraciones y el *scope* obligatorio. Se pega completa y sin cambios:

- `IvaRetailSurchargeOperationClass`: las tres operaciones del art. 156 —entrega a comerciante
  minorista que no sea sociedad mercantil, adquisición intracomunitaria o importación de ese
  comerciante, y adquisición con inversión del sujeto pasivo del art. 84.uno.2.º—, con la variante
  de la importación separada de la adquisición intracomunitaria porque el art. 158 las nombra por
  separado.
- `IvaRetailSurchargeExcludedProductClass`: las quince variantes del art. 59.2 del RIVA.
- `IvaRetailSurchargeSubjection`: las dos únicas salidas del ticket, `surcharge_applies` y
  `surcharge_taxable_base`, con la base del Impuesto como entrada.

```catala-metadata
declaration enumeration IvaRetailSurchargeOperationClass:
  # Art. 156: operaciones en las que se exige el recargo de equivalencia.
  -- DeliveryToRetailTraderThatIsNotAMerchantCompany
  -- IntraCommunityAcquisitionByRetailTrader
  -- ImportationByRetailTrader
  -- AcquisitionUnderReverseChargeByRetailTrader

declaration enumeration IvaRetailSurchargeExcludedProductClass:
  # RIVA 59.2: artículos y productos nunca sometidos al recargo de equivalencia.
  -- MotorVehiclesAndTrailers
  -- VesselsAndShips
  -- Aircraft
  -- VehicleAccessoriesAndSpareParts
  -- JewelleryPreciousStonesAndPreciousMetals
  -- LuxuryFurGarments
  -- OriginalArtworksAntiquesAndCollectables
  -- PreviouslyUsedGoods
  -- PoultryAndBeekeepingEquipment
  -- HydrocarbonProductsSubjectToExciseDuties
  -- IndustrialMachinery
  -- ConstructionMaterials
  -- MineralsExceptCoal
  -- UnmanufacturedIronSteelAndOtherMetals
  -- InvestmentGold

declaration scope IvaRetailSurchargeSubjection:
  # Arts. 156, 157 y 160: sujeción, supuestos de no aplicación y base imponible.
  input operation_class content IvaRetailSurchargeOperationClass
  input operation_is_subject_and_not_exempt_from_vat content boolean
  input buyer_is_a_retail_trader_that_is_not_a_merchant_company content boolean
  input buyer_accredits_not_being_under_the_retail_surcharge_regime content boolean
  input seller_is_under_the_agriculture_regime content boolean
  input goods_are_not_the_object_of_the_buyer_trade content boolean
  input excluded_product_class content optional of IvaRetailSurchargeExcludedProductClass
  input vat_taxable_base_of_the_operation content money
  output surcharge_applies content boolean
  output surcharge_taxable_base content money
```


## La implementación

```catala
scope IvaRetailSurchargeSubjection:
  # Contrato del llamador, entrada por entrada.
  # -- operation_class: cuál de las tres operaciones del art. 156 se realiza. No modula el resultado
  #    (decisión 1): tipifica la operación y su consecuencia de sujeto es el art. 158.
  # -- operation_is_subject_and_not_exempt_from_vat: cierto si la operación está «sujeta y no
  #    exenta del Impuesto sobre el Valor Añadido» (art. 156, párrafo primero). La calificación de
  #    los arts. 4, 5, 7, 20 a 25 y 84 es del núcleo y el régimen no la repite.
  # -- buyer_is_a_retail_trader_that_is_not_a_merchant_company: cierto si el adquirente es el
  #    comerciante minorista «que no sea sociedad mercantil» del art. 156.1.º, al que remiten los
  #    números 2.º y 3.º. La condición de comerciante minorista del art. 148 y del art. 59.1 del
  #    RIVA la califica el llamador (`W4-IVR-05`).
  # -- buyer_accredits_not_being_under_the_retail_surcharge_regime: cierto si el comerciante
  #    adquirente «acredita, en la forma que reglamentariamente se determine, no estar sometido al
  #    régimen especial» (art. 157.1.º).
  # -- seller_is_under_the_agriculture_regime: cierto si la entrega la efectúa un sujeto pasivo
  #    «acogido al régimen especial de la agricultura, ganadería y pesca» (art. 157.2.º).
  # -- goods_are_not_the_object_of_the_buyer_trade: cierto si los bienes «no sean objeto de
  #    comercio por el adquirente» (art. 157.3.º).
  # -- excluded_product_class: la variante del art. 59.2 del RIVA en que cae el artículo, o `Absent`
  #    si no está en la lista (art. 157.4.º y decisión 3).
  # -- vat_taxable_base_of_the_operation: la base imponible del Impuesto para la misma operación,
  #    tal como la publica el núcleo de los arts. 78 y 79 (art. 160 y decisión 4). Entra calculada y
  #    sin acotar: el régimen no la reconstruye ni le pone suelo.

  # Art. 156, párrafo primero: «El recargo de equivalencia se exigirá en las siguientes operaciones
  # que estén sujetas y no exentas del Impuesto sobre el Valor Añadido», y números 1.º a 3.º: las
  # entregas a comerciantes minoristas que no sean sociedades mercantiles, sus adquisiciones
  # intracomunitarias o importaciones y sus adquisiciones con inversión del sujeto pasivo remiten
  # todas al mismo adquirente (decisión 1). Es la regla general de la cadena de excepciones del
  # art. 157.
  label retail_surcharge_subjection_art_156
  definition surcharge_applies equals
    operation_is_subject_and_not_exempt_from_vat
      and buyer_is_a_retail_trader_that_is_not_a_merchant_company

  # Art. 157.1.º: «Las entregas efectuadas a comerciantes que acrediten […] no estar sometidos al
  # régimen especial del recargo de equivalencia». Excepción legal con `label`/`exception`
  # (AGENTS.md §1.2 y decisión 2): la operación sale del recargo.
  label no_subjection_by_accreditation_art_157_1
  exception retail_surcharge_subjection_art_156
  definition surcharge_applies
  under condition buyer_accredits_not_being_under_the_retail_surcharge_regime
  consequence equals false

  # Art. 157.2.º: «Las entregas efectuadas por los sujetos pasivos acogidos al régimen especial de
  # la agricultura, ganadería y pesca». Se encadena a la excepción anterior, no a la regla general.
  label no_subjection_by_agriculture_regime_art_157_2
  exception no_subjection_by_accreditation_art_157_1
  definition surcharge_applies
  under condition seller_is_under_the_agriculture_regime
  consequence equals false

  # Art. 157.3.º: «Las entregas, adquisiciones intracomunitarias e importaciones de bienes de
  # cualquier naturaleza que no sean objeto de comercio por el adquirente». Se encadena a la
  # excepción del número anterior.
  label no_subjection_for_goods_outside_the_buyer_trade_art_157_3
  exception no_subjection_by_agriculture_regime_art_157_2
  definition surcharge_applies
  under condition goods_are_not_the_object_of_the_buyer_trade
  consequence equals false

  # Art. 157.4.º: «Las operaciones del número anterior relativas a artículos excluidos de la
  # aplicación del régimen especial del recargo de equivalencia»; la lista de artículos excluidos es
  # el art. 59.2 del RIVA y llega como enumeración del llamador (decisión 3). `Absent` no excluye
  # nada: la variante tiene que estar presente para que el recargo decaiga.
  label no_subjection_for_excluded_products_art_157_4
  exception no_subjection_for_goods_outside_the_buyer_trade_art_157_3
  definition surcharge_applies
  under condition
    (match excluded_product_class with pattern
     -- Absent: false
     -- Present content excluded_product: true)
  consequence equals false

  # Art. 160: «La base imponible del recargo de equivalencia será la misma que resulte para el
  # Impuesto sobre el Valor Añadido». La cadena no tiene ni un producto ni un cociente: el importe
  # entra ya redondeado por el núcleo y se publica tal cual, con el signo que traiga, y solo cae a
  # `$0.00` cuando el recargo no se exige (decisiones 4, 5, 6 y 7).
  definition surcharge_taxable_base equals
    if surcharge_applies then vat_taxable_base_of_the_operation else $0.00
```
