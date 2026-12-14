> Using Iva_taxable_base

# Tests (Coder) — W4-IVA-01. Base imponible del art. 78 LIVA

El umbral del backlog es `$0` —«art. 78.uno (operación sin contraprestación) y art. 78.tres (partida
excluida de importe cero)»— y se prueba en sus dos literales, porque el inferior sería un importe
negativo y la base conserva el signo en lugar de acotarse:

| Umbral | Literal | Caso |
| :--- | :--- | :--- |
| `$0` del art. 78.uno | `$0.00` | `Uno_Contraprestacion_Cero`: contraprestación nula y ninguna partida → `$0.00` |
| `$0` del art. 78.uno | `$0.01` | `Uno_Contraprestacion_Un_Centimo`: `$0.01` de contraprestación → `$0.01` |
| `$0` del art. 78.tres | `$0.00` | `Tres_Uno_Indemnizacion_Cero`: indemnización nula → la base no se mueve |
| `$0` del art. 78.tres | `$0.01` | `Tres_Uno_Indemnizacion_Un_Centimo`: `$0.01` menos de base |

La clase de entrada del ticket, `negative_money`, se cubre en el apartado 5 con cuatro signos
negativos: una contraprestación negativa, unas exclusiones que superan la contraprestación, una
contraprestación nula con exclusiones positivas —el caso que ADR 026 §1.4 pide añadir— y un interés
excluido mayor que la base.

Los importes esperados están calculados a mano desde el art. 78. El módulo solo suma y resta
importes legales en `money`, de modo que cada resultado es exacto y no hay ningún redondeo que
reproducir (decisión 1 del módulo y ADR 003 §3.b). Los tres casos que ADR 026 §1.1 a §1.4 fija con
cifra —930,00 del interés excludente, 1.210,00 y 395,00 de la cuota del apartado cuatro y las bases
negativas sin suelo— se reproducen con esos mismos importes.

## 1. Art. 78.uno — la base es el importe total de la contraprestación

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Uno_Contraprestacion_Como_Base:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Uno_Contraprestacion_Como_Base:
  # Art. 78.uno: «La base imponible del impuesto estará constituida por el importe total de la
  # contraprestación de las operaciones sujetas al mismo procedente del destinatario o de
  # terceras personas». Sin ninguna partida de los apartados dos y tres, la base es la
  # contraprestación.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Uno_Contraprestacion_Cero:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Uno_Contraprestacion_Cero:
  # Frontera del umbral `$0` del ticket: una operación sin contraprestación. La base es `$0.00`.
  definition result.consideration_amount equals $0.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Uno_Contraprestacion_Un_Centimo:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Uno_Contraprestacion_Un_Centimo:
  # Frontera del umbral `$0` del ticket en su punto superior: `$0.01` de contraprestación y ninguna
  # partida, de modo que la base recoge el céntimo entero.
  definition result.consideration_amount equals $0.01
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $0.01
```

## 2. Art. 78.dos — las partidas que se incluyen en el concepto de contraprestación

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Dos_Uno_Comisiones_Portes_Transporte_Seguros:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Dos_Uno_Comisiones_Portes_Transporte_Seguros:
  # Art. 78.dos.1.º, párrafo primero: «Los gastos de comisiones, portes y transporte, seguros,
  # primas por prestaciones anticipadas y cualquier otro crédito efectivo a favor de quien realice
  # la entrega o preste el servicio». Se suman a la contraprestación.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $150.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,150.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Dos_Tres_Subvenciones_Vinculadas_Al_Precio:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Dos_Tres_Subvenciones_Vinculadas_Al_Precio:
  # Art. 78.dos.3.º: «Las subvenciones vinculadas directamente al precio de las operaciones sujetas
  # al Impuesto».
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $200.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,200.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Dos_Cuatro_Tributos_Y_Gravamenes:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Dos_Cuatro_Tributos_Y_Gravamenes:
  # Art. 78.dos.4.º: «Los tributos y gravámenes de cualquier clase que recaigan sobre las mismas
  # operaciones gravadas, excepto el propio Impuesto sobre el Valor Añadido».
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $50.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,050.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Dos_Cinco_Percepciones_Retenidas:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Dos_Cinco_Percepciones_Retenidas:
  # Art. 78.dos.5.º: «Las percepciones retenidas con arreglo a derecho por el obligado a efectuar la
  # prestación en los casos de resolución de las operaciones sujetas al impuesto».
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $80.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,080.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Dos_Seis_Envases_Y_Embalajes:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Dos_Seis_Envases_Y_Embalajes:
  # Art. 78.dos.6.º: «El importe de los envases y embalajes, incluso los susceptibles de devolución,
  # cargado a los destinatarios de la operación».
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $30.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,030.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Dos_Siete_Deudas_Asumidas_Por_El_Destinatario:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Dos_Siete_Deudas_Asumidas_Por_El_Destinatario:
  # Art. 78.dos.7.º: «El importe de las deudas asumidas por el destinatario de las operaciones
  # sujetas como contraprestación total o parcial de las mismas».
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $25.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,025.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Dos_Todas_Las_Partidas_Que_Se_Incluyen:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Dos_Todas_Las_Partidas_Que_Se_Incluyen:
  # Art. 78.dos, números 1.º y 3.º a 7.º: las seis partidas que integran el concepto de
  # contraprestación concurren a la vez. El número 2.º está derogado y no aporta nada.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $150.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $200.00
  definition result.taxes_and_levies_amount equals $50.00
  definition result.retained_perceptions_amount equals $80.00
  definition result.packaging_and_containers_amount equals $30.00
  definition result.debts_assumed_by_recipient_amount equals $25.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,535.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Dos_Uno_Interes_Excluido:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Dos_Uno_Interes_Excluido:
  # Art. 78.dos.1.º, párrafo segundo: «no se incluirán en la contraprestación los intereses por el
  # aplazamiento en el pago del precio en la parte en que dicho aplazamiento corresponda a un
  # período posterior a la entrega». Es la cifra de ADR 026 §1.1: 1.000,00 de contraprestación que
  # ya comprende el interés, menos los 70,00 excludentes.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $70.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $930.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Dos_Uno_Exceso_Sobre_El_Tipo_Usual_No_Se_Suma:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Dos_Uno_Exceso_Sobre_El_Tipo_Usual_No_Se_Suma:
  # Art. 78.dos.1.º, párrafo cuarto: «En ningún caso se considerará interés la parte de la
  # contraprestación que exceda del usualmente aplicado en el mercado para similares
  # operaciones». El exceso no entra en la aritmética —ADR 026 §1.1—: la contraprestación lo
  # comprende ya y la base es 1.000,00, no 1.030,00.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $30.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Dos_Uno_Interes_Con_Comisiones:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Dos_Uno_Interes_Con_Comisiones:
  # Art. 78.dos.1.º, párrafos primero y segundo: las comisiones accesorias se incluyen y el interés
  # excludente se resta, con el exceso sobre el tipo usual de mercado dentro de la contraprestación
  # y fuera de la aritmética (ADR 026 §1.1).
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $100.00
  definition result.price_deferral_interest_amount equals $70.00
  definition result.interest_excess_over_usual_market_amount equals $30.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,030.00
```

## 3. Art. 78.tres — las partidas que no se incluyen en la base imponible

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Tres_Uno_Indemnizaciones:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Tres_Uno_Indemnizaciones:
  # Art. 78.tres.1.º: «Las cantidades percibidas por razón de indemnizaciones [...] que, por su
  # naturaleza y función, no constituyan contraprestación o compensación». Se restan de la base.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $250.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $750.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Tres_Dos_Descuentos_Previos_O_Simultaneos:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Tres_Dos_Descuentos_Previos_O_Simultaneos:
  # Art. 78.tres.2.º: «Los descuentos y bonificaciones [...] que se concedan previa o
  # simultáneamente al momento en que la operación se realice y en función de ella».
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $100.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $900.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Tres_Tres_Sumas_En_Nombre_Y_Por_Cuenta_Del_Cliente:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Tres_Tres_Sumas_En_Nombre_Y_Por_Cuenta_Del_Cliente:
  # Art. 78.tres.3.º: «Las sumas pagadas en nombre y por cuenta del cliente en virtud de mandato
  # expreso del mismo».
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $300.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $700.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Tres_Las_Tres_Exclusiones:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Tres_Las_Tres_Exclusiones:
  # Art. 78.tres, números 1.º a 3.º: las tres partidas concurren a la vez y se restan las tres, sin
  # que ninguna excluya a otra (decisión 4 del módulo).
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $250.00
  definition result.prior_or_simultaneous_discounts_amount equals $100.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $300.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $350.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Tres_Uno_Indemnizacion_Cero:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Tres_Uno_Indemnizacion_Cero:
  # Frontera del umbral `$0` del ticket en la partida excluida del art. 78.tres.1.º: una
  # indemnización de `$0.00` no altera la base.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Tres_Uno_Indemnizacion_Un_Centimo:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Tres_Uno_Indemnizacion_Un_Centimo:
  # Frontera del umbral `$0` del ticket en su punto superior para una partida que se resta: `$0.01`
  # de indemnización minoran la base en un céntimo exacto.
  definition result.consideration_amount equals $1,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.01
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $999.99
```

## 4. Art. 78.cuatro — la cuota no repercutida expresamente y sus dos excepciones

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Cuatro_Cuota_No_Repercutida_Sin_Excepcion:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Cuatro_Cuota_No_Repercutida_Sin_Excepcion:
  # Art. 78.cuatro, párrafo primero: «se entenderá que la contraprestación no incluyó dichas
  # cuotas». Con la repercusión expresa obligatoria la presunción juega y no hay ningún ajuste: la
  # cuota no se suma nunca y aquí tampoco se resta (ADR 026 §1.2).
  definition result.consideration_amount equals $1,210.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $210.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,210.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Cuatro_Excepcion_Uno_Repercusion_No_Obligatoria:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Cuatro_Excepcion_Uno_Repercusion_No_Obligatoria:
  # Art. 78.cuatro, excepción 1.ª: «Los casos en que la repercusión expresa del impuesto no fuese
  # obligatoria». El booleano vale falso —la repercusión no es obligatoria— y la cuota, que el
  # número 4.º del apartado dos aparta del concepto de contraprestación, se resta (ADR 026 §1.2 y
  # §1.3).
  definition result.consideration_amount equals $1,210.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $210.00
  definition result.express_vat_repercussion_is_mandatory equals false
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Cuatro_Excepcion_Dos_Resolucion_Con_Percepciones:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Cuatro_Excepcion_Dos_Resolucion_Con_Percepciones:
  # Art. 78.cuatro, excepción 2.ª: «Los supuestos a que se refiere el apartado dos, número 5.º de
  # este artículo». La operación se resuelve con percepciones retenidas y la cuota se resta aunque
  # la repercusión expresa sea obligatoria.
  definition result.consideration_amount equals $1,210.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $210.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals true
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Cuatro_Las_Dos_Excepciones_Una_Sola_Resta:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Cuatro_Las_Dos_Excepciones_Una_Sola_Resta:
  # Art. 78.cuatro, excepciones 1.ª y 2.ª concurrentes: 605,00 de contraprestación menos 210,00 de
  # cuota, que es la cifra de ADR 026 §1.2. La cuota se resta **una sola vez** (395,00 y no 185,00) y
  # no se suma nunca.
  definition result.consideration_amount equals $605.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $210.00
  definition result.express_vat_repercussion_is_mandatory equals false
  definition result.transaction_is_resolved_with_retained_perceptions equals true
  assertion result.taxable_base = $395.00
```

## 5. El signo de la base (clase `negative_money`) y los casos completos

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Negativo_Contraprestacion_Negativa:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Negativo_Contraprestacion_Negativa:
  # Clase de entrada `negative_money` con el signo en la contraprestación: el art. 78.uno no la
  # acota y el módulo publica el importe tal cual llega (decisión 7 y ADR 026 §1.4).
  definition result.consideration_amount equals -$100.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = -$100.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Negativo_Exclusiones_Superan_La_Contraprestacion:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Negativo_Exclusiones_Superan_La_Contraprestacion:
  # Clase de entrada `negative_money` con las exclusiones por encima de la contraprestación: la base
  # es negativa y **no** se acota en `$0` (decisión 7, ADR 003 §4.1 y ADR 026 §1.4). Una
  # contraprestación que no cubre las exclusiones es error del llamador y el signo se ve.
  definition result.consideration_amount equals $500.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $1,050.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = -$550.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Negativo_Contraprestacion_Nula_Con_Exclusiones_Positivas:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Negativo_Contraprestacion_Nula_Con_Exclusiones_Positivas:
  # Clase de entrada `negative_money` en el caso que ADR 026 §1.4 pide añadir: contraprestación
  # nula y exclusiones positivas. El resultado es negativo y no un cero, que es lo que un suelo `$0`
  # ocultaría.
  definition result.consideration_amount equals $0.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $0.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $1,100.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = -$1,100.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Negativo_Interes_Excluido_Mayor_Que_La_Contraprestacion:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Negativo_Interes_Excluido_Mayor_Que_La_Contraprestacion:
  # Clase de entrada `negative_money` por la vía del art. 78.dos.1.º, párrafo segundo: el interés
  # excluido supera la contraprestación y la base conserva el signo.
  definition result.consideration_amount equals $750.00
  definition result.commissions_freight_transport_and_insurance_amount equals $0.00
  definition result.price_deferral_interest_amount equals $1,000.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $0.00
  definition result.taxes_and_levies_amount equals $0.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $0.00
  definition result.prior_or_simultaneous_discounts_amount equals $0.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $0.00
  definition result.vat_quota_not_expressly_charged_amount equals $0.00
  definition result.express_vat_repercussion_is_mandatory equals true
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = -$250.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Mix_Completo:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Mix_Completo:
  # Art. 78 completo: contraprestación con el interés dentro, las seis partidas que se incluyen, el
  # interés excludente con su exceso fuera de la aritmética, las tres exclusiones del apartado tres
  # y la cuota del apartado cuatro con la excepción 1.ª.
  definition result.consideration_amount equals $2,000.00
  definition result.commissions_freight_transport_and_insurance_amount equals $300.00
  definition result.price_deferral_interest_amount equals $120.00
  definition result.interest_excess_over_usual_market_amount equals $30.00
  definition result.subsidies_linked_to_price_amount equals $100.00
  definition result.taxes_and_levies_amount equals $50.00
  definition result.retained_perceptions_amount equals $20.00
  definition result.packaging_and_containers_amount equals $10.00
  definition result.debts_assumed_by_recipient_amount equals $5.00
  definition result.indemnities_amount equals $200.00
  definition result.prior_or_simultaneous_discounts_amount equals $80.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $60.00
  definition result.vat_quota_not_expressly_charged_amount equals $315.00
  definition result.express_vat_repercussion_is_mandatory equals false
  definition result.transaction_is_resolved_with_retained_perceptions equals false
  assertion result.taxable_base = $1,710.00
```

```catala
#[test]
declaration scope Test_W4IVA01_Coder_Mix_Completo_Con_Las_Dos_Excepciones:
  output result scope Iva_taxable_base.IvaTaxableBase

scope Test_W4IVA01_Coder_Mix_Completo_Con_Las_Dos_Excepciones:
  # Art. 78 completo con las dos excepciones del apartado cuatro concurrentes: la cuota se resta una
  # sola vez y la base no se suma la cuota en ninguna rama (ADR 026 §1.2).
  definition result.consideration_amount equals $1,500.00
  definition result.commissions_freight_transport_and_insurance_amount equals $120.00
  definition result.price_deferral_interest_amount equals $80.00
  definition result.interest_excess_over_usual_market_amount equals $0.00
  definition result.subsidies_linked_to_price_amount equals $50.00
  definition result.taxes_and_levies_amount equals $30.00
  definition result.retained_perceptions_amount equals $0.00
  definition result.packaging_and_containers_amount equals $0.00
  definition result.debts_assumed_by_recipient_amount equals $0.00
  definition result.indemnities_amount equals $100.00
  definition result.prior_or_simultaneous_discounts_amount equals $30.00
  definition result.sums_paid_in_name_and_on_behalf_of_client_amount equals $20.00
  definition result.vat_quota_not_expressly_charged_amount equals $189.00
  definition result.express_vat_repercussion_is_mandatory equals false
  definition result.transaction_is_resolved_with_retained_perceptions equals true
  assertion result.taxable_base = $1,281.00
```
