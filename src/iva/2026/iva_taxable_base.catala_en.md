> Module Iva_taxable_base
> Using Fiscal_types

# W4-IVA-01 — Base imponible: importe total de la contraprestación y partidas que se incluyen y se excluyen (art. 78)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-01`; artículos: LIVA 78). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `99bf7254322e8905fb6156991e24e204148ff7e0e315cda8294c6e9ed8fa9ca0`) al implementar el bloque `catala`.

```catala-metadata
declaration scope IvaTaxableBase:
  # Art. 78.uno: la base imponible es el importe total de la contraprestación.
  # Art. 78.dos y 78.tres: partidas que se incluyen y que no se incluyen en ella.
  # Art. 78.cuatro: cuotas repercutidas que no se consignaron expresamente en factura.
  # `consideration_amount` es «el importe total de la contraprestación» del 78.uno: llega
  # con todo lo que el destinatario paga dentro, incluidos el interés por aplazamiento y su
  # exceso sobre el tipo usual de mercado (ADR 026 §1.1).
  input consideration_amount content money
  input commissions_freight_transport_and_insurance_amount content money
  # Art. 78.dos.1.º, párrafos segundo a cuarto: se resta de la contraprestación la parte que
  # el precepto excluye —retribución de una operación financiera de aplazamiento exenta por
  # el art. 20.uno.18.ª.c) y constada separadamente en factura— y nada más.
  # `interest_excess_over_usual_market_amount` se declara para que el llamador publique el
  # reparto, pero no entra en la aritmética: «en ningún caso se considerará interés la parte
  # de la contraprestación que exceda del usualmente aplicado en el mercado», de modo que el
  # exceso no es un interés excludable y ya está dentro de la contraprestación del campo
  # anterior. Sumarlo lo contaría dos veces; restarlo lo excluiría contra el texto (ADR 026
  # §1.1).
  input price_deferral_interest_amount content money
  input interest_excess_over_usual_market_amount content money
  input subsidies_linked_to_price_amount content money
  input taxes_and_levies_amount content money
  input retained_perceptions_amount content money
  input packaging_and_containers_amount content money
  input debts_assumed_by_recipient_amount content money
  input indemnities_amount content money
  input prior_or_simultaneous_discounts_amount content money
  input sums_paid_in_name_and_on_behalf_of_client_amount content money
  # Art. 78.cuatro: la presunción del párrafo primero —la contraprestación no incluyó la
  # cuota no repercutida expresamente— no produce ningún ajuste; sus dos excepciones la
  # invierten, de modo que la cuota, que el 78.dos.4.º aparta del concepto de
  # contraprestación, se resta de la base UNA sola vez aunque concurran las dos. La cuota no
  # se suma nunca (ADR 026 §1.2).
  # `express_vat_repercussion_is_mandatory` publica el hecho del que depende la excepción
  # 1.ª y no su consecuencia: verdadero si la repercusión expresa del impuesto es obligatoria
  # —la presunción juega y no hay resta— y falso si no lo es —concurre la excepción y la
  # cuota se resta—; su determinación depende de los arts. 84, 86 y 88 de la Ley (ADR 026
  # §1.3).
  input vat_quota_not_expressly_charged_amount content money
  input express_vat_repercussion_is_mandatory content boolean
  input transaction_is_resolved_with_retained_perceptions content boolean
  internal included_amounts_total content money
  internal excluded_amounts_total content money
  # Art. 78.cuatro: la cuota que la contraprestación comprende cuando concurre una de las
  # dos excepciones y que por el 78.dos.4.º se aparta de la base; vale $0 si no concurre
  # ninguna.
  internal vat_quota_included_in_consideration content money
  # Art. 78.uno: la base conserva el signo. El precepto no manda acotarla en $0 y una
  # contraprestación que no cubre las exclusiones es error del llamador (ADR 003 §4.4,
  # ADR 023 §2 y ADR 026 §1.4).
  output taxable_base content money
```
