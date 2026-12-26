> Module Ip_asset_attribution

# W5-IP-06 — Titularidad de los elementos patrimoniales, bienes gananciales y adquisiciones con precio aplazado o reserva de dominio

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (IP_19_1991, ejercicio 2026).

###### Artículo 7. Titularidad de los elementos patrimoniales.

Los bienes y derechos se atribuirán a los sujetos pasivos según la normas sobre titularidad jurídica aplicables en cada caso y en función de las pruebas aportadas por aquéllos o de las descubiertas por la Administración.

En su caso, serán de aplicación las normas sobre titularidad jurídica de los bienes y derechos contenidas en las disposiciones reguladoras del régimen económico del matrimonio, así como en los preceptos de la legislación civil aplicables en cada caso a las relaciones patrimoniales entre los miembros de la familia.

La titularidad de los bienes y derechos que conforme a las disposiciones o pactos reguladores del correspondiente régimen económico matrimonial, sean comunes a ambos cónyuges, se atribuirá por mitad a cada uno de ellos, salvo que se justifique otra cuota de participación.

Cuando no resulte debidamente acreditada la titularidad de los bienes o derechos, la Administración Tributaria tendrá derecho a considerar como titular a quien figure como tal en un registro fiscal u otros de carácter público.

Las cargas, gravámenes, deudas y obligaciones, se atribuirán a los sujetos pasivos según las reglas y criterios de los párrafos anteriores.

###### Artículo 8. Bienes o derechos adquiridos con precio aplazado o reserva de dominio.

Uno. Cuando se trate de la adquisición de bienes o derechos con contraprestación aplazada, en todo o en parte, el valor del elemento patrimonial que resulte de las normas del Impuesto, se imputará íntegramente al adquirente del mismo, quien incluirá entre sus deudas la parte de la contraprestación aplazada.

Por su parte, el vendedor incluirá entre los derechos de su patrimonio el crédito correspondiente a la parte de la contraprestación aplazada.

Dos. En caso de venta de bienes con reserva de dominio, mientras la propiedad no se transmita al adquirente, el derecho de éste se computará por la totalidad de las cantidades que hubiera entregado hasta la fecha del devengo del Impuesto, constituyendo dichas cantidades deudas del vendedor, que será a quien se impute el valor del elemento patrimonial que resulte de las normas del Impuesto.

### CAPÍTULO IV. Base imponible

```catala-metadata
# Arts. 7 y 8 de la Ley 19/1991: atribución de la titularidad de los elementos patrimoniales,
# reparto por mitad de los bienes gananciales y cómputo de las adquisiciones con precio aplazado
# o con reserva de dominio. Son reglas de atribución: el valor llega calculado del capítulo IV.
declaration scope IpAssetAttribution:
  # Art. 7, párr. 1 LIP: «Los bienes y derechos se atribuirán a los sujetos pasivos según la normas
  # sobre titularidad jurídica aplicables en cada caso y en función de las pruebas».
  input asset_value content money
  # Art. 7, párr. 3 LIP: bienes y derechos comunes a ambos cónyuges según el régimen económico
  # matrimonial.
  input asset_is_common_to_spouses content boolean
  # Art. 7, párr. 3 LIP: «salvo que se justifique otra cuota de participación». Hecho del llamador;
  # el módulo protege el divisor.
  input proven_marriage_share content decimal
  # Art. 7, párr. 4 LIP: cuando no se acredita la titularidad, se considera titular a quien figure
  # en un registro fiscal u otros de carácter público.
  input registral_title_holder_is_taxpayer content boolean
  output attributed_share content decimal
  output attributed_value content money

declaration scope IpDeferredPriceAllocation:
  # Art. 8.1 LIP: «el valor del elemento patrimonial que resulte de las normas del Impuesto, se
  # imputará íntegramente al adquirente del mismo».
  input asset_value content money
  # Art. 8.1 LIP: el adquirente «incluirá entre sus deudas la parte de la contraprestación
  # aplazada» y el vendedor «incluirá entre los derechos de su patrimonio el crédito
  # correspondiente».
  input deferred_consideration_value content money
  # Art. 8.2 LIP: venta con reserva de dominio; mientras la propiedad no se transmite, el valor se
  # imputa al vendedor.
  input sale_with_reserved_domain content boolean
  # Art. 8.2 LIP: «el derecho de éste se computará por la totalidad de las cantidades que hubiera
  # entregado hasta la fecha del devengo», que son deudas del vendedor.
  input amounts_paid_by_buyer_before_accrual content money
  output buyer_asset_value content money
  output buyer_debt_value content money
  output seller_right_value content money
  output seller_asset_value content money
```

```catala
scope IpAssetAttribution:
  label ownership_allocation_art_7
  definition attributed_share equals 0%
  exception ownership_allocation_art_7
  definition attributed_share
  under condition asset_is_common_to_spouses
  consequence equals if proven_marriage_share > 0.0 then proven_marriage_share else 50%
  exception ownership_allocation_art_7
  definition attributed_share
  under condition asset_is_common_to_spouses = false and registral_title_holder_is_taxpayer
  consequence equals 100%
  definition attributed_value equals money of ((decimal of asset_value) * attributed_share)

scope IpDeferredPriceAllocation:
  label reserved_domain_buyer_asset_art_8_2
  definition buyer_asset_value equals asset_value
  exception reserved_domain_buyer_asset_art_8_2
  definition buyer_asset_value
  under condition sale_with_reserved_domain
  consequence equals $0.00
  label reserved_domain_buyer_debt_art_8_2
  definition buyer_debt_value equals deferred_consideration_value
  exception reserved_domain_buyer_debt_art_8_2
  definition buyer_debt_value
  under condition sale_with_reserved_domain
  consequence equals $0.00
  label reserved_domain_seller_right_art_8_2
  definition seller_right_value equals deferred_consideration_value
  exception reserved_domain_seller_right_art_8_2
  definition seller_right_value
  under condition sale_with_reserved_domain
  consequence equals amounts_paid_by_buyer_before_accrual
  label reserved_domain_seller_asset_art_8_2
  definition seller_asset_value equals $0.00
  exception reserved_domain_seller_asset_art_8_2
  definition seller_asset_value
  under condition sale_with_reserved_domain
  consequence equals asset_value
```
