> Module Isd_cataluna_donation_nonprofit

# W8-CT-30 — ISD 2026 · Cataluña · Donaciones · entidades sin ánimo de lucro

```catala-metadata
declaration scope CataloniaIsdDonationNonprofit:
  input gift_amount content money
  input general_interest_entity content boolean
  input excluded_entity content boolean
  input real_estate content boolean
  input registration_years content integer
  input operating_since_creation content boolean
  input accounts_current content boolean
  input delivery_date content date
  input document_date content date
  input mandatory_contents content boolean
  input money_gift content boolean
  input direct_creditor_transfer content boolean
  input recipient_transfer content boolean
  input purpose_met content boolean
  input application_date content optional of date
  input extension_justified content boolean
  input return_clause content boolean
  input proven_return content money
  output nonprofit_reduction content money
  output nonprofit_reduction_exact content decimal
  output rectification_available content boolean
```

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1187-1199`

###### Artículo 632-23. Supuesto de aplicación.

1\. En las donaciones, y en el resto de transmisiones lucrativas entre vivos que sean equiparables, recibidas de fundaciones y asociaciones que cumplen finalidades de interés general, hayan sido o no declaradas de utilidad pública, inscritas en los registros de fundaciones y de asociaciones adscritos a la dirección general correspondiente del Departamento de Justicia, o en registros análogos de otras administraciones públicas, el contribuyente puede aplicar a la base imponible una reducción del 95 %. A efectos de esta reducción, se consideran asociaciones que cumplen finalidades de interés general las que han sido declaradas de utilidad pública y todas las que promueven actividades cuyo beneficio no esté restringido exclusivamente a sus asociados.

2\. Quedan excluidas de la aplicación de la reducción a la que se refiere el apartado 1:

a) Las donaciones recibidas de las entidades inscritas en el censo de asociaciones y fundaciones vinculadas a partidos políticos vinculados al registro mencionado en el apartado 1 y de entidades análoga inscritas en otras administraciones públicas.

b) Las donaciones recibidas de partidos políticos, de asociaciones religiosas o deportivas y de las organizaciones empresariales y sindicales inscritas en registros específicos de la Generalitat o de otras administraciones públicas.

c) Las donaciones recibidas de asociaciones que queden excluidas de la concesión de ayudas públicas en virtud de lo establecido en el artículo 4 de la Ley orgánica reguladora del derecho de asociación.

d) Las donaciones de bienes inmuebles.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1201-1231`

###### Artículo 632-24. Requisitos.

1\. Para poder disfrutar de la reducción establecida por esta subsección, es necesario que se cumplan los siguientes requisitos:

a) La entidad donante debe estar inscrita en el registro correspondiente con una antelación mínima de dos años a la realización de la donación y estar operativa desde que se constituyó. Además, las fundaciones y las asociaciones declaradas de utilidad pública deben estar al corriente de la presentación de las cuentas anuales en los registros correspondientes.

b) La donación debe realizarse dentro del marco de los fines propios de la entidad donante y debe formalizarse en documento público o privado, otorgado por el donante y el donatario, en el plazo de un mes, a contar desde la entrega de la cosa o cantidad. Este documento debe contener, como mínimo, la siguiente información:

1.º La identificación de la entidad donante (denominación, NIF, domicilio social y número en el correspondiente registro de entidades).

2.º La identificación del donatario (nombre y apellidos, NIF o NIE y domicilio fiscal).

3.º El ámbito de actuación o fines de la entidad, de acuerdo con sus estatutos.

4.º La cosa o cantidad objeto de la donación.

5.º El motivo de la donación y los fines o usos a los que el donatario debe aplicar la cosa o cantidad.

6.º La previsión expresa, si procede, de la reversión parcial del exceso no aplicado por el donatario al fin o uso mencionados en el punto 5.º

c) Si se trata de una donación de dinero, la entrega debe realizarse por una de las dos siguientes vías:

1.º Por transferencia bancaria a una cuenta nominativa del donatario, que debe destinar la totalidad de la donación a los fines establecidos en el documento al que se refiere la letra b) en el plazo de seis meses, a contar desde la fecha de este documento, ampliable a seis meses más por causa justificada y debidamente acreditada.

2.º Por transferencia directa de la entidad donante a la cuenta bancaria del acreedor del donatario por la prestación de servicios o entrega de bienes de los que este haya sido beneficiario que queden amparados en el documento de la donación a la que se refiere la letra b)*.*

2\. Salvo en el supuesto establecido por el párrafo siguiente, el incumplimiento por parte del donatario de la aplicación de la cosa o cantidad recibida a los fines o usos recogidos en el documento al que se refiere la letra b) conlleva la pérdida total de la reducción, con aplicación de los intereses de demora correspondientes y sin perjuicio de los recargos y las sanciones que puedan resultar aplicables de acuerdo con la normativa tributaria general.

Si una vez efectuada la donación resulta que es excesiva, en términos cuantitativos o temporales, y el donatario devuelve este exceso a la entidad donante porque así lo establece expresamente el documento de donación al que se refiere el punto 6.º de la letra b), el contribuyente puede solicitar la rectificación de la autoliquidación con devolución, si procede, de la parte de la cuota que representa este exceso, con la acreditación previa del retorno a la entidad de este exceso por cualquier medio de prueba admitido en derecho.

3\. El plazo para presentar e ingresar la autoliquidación del impuesto es de un mes, a contar desde la fecha de entrega de la cosa o cantidad.

```catala
scope CataloniaIsdDonationNonprofit:
  definition rectification_available equals
    return_clause and proven_return > $0 and proven_return <= gift_amount
    and general_interest_entity and not excluded_entity and not real_estate
    and registration_years >= 2 and operating_since_creation and accounts_current
    and mandatory_contents and document_date >= delivery_date
    and document_date <= (Date.add_round_down of delivery_date, 1 month)
    and (not money_gift or direct_creditor_transfer or recipient_transfer)

  label ordinary_reduction
  definition nonprofit_reduction_exact equals
    let deadline equals
      if extension_justified then Date.add_round_down of document_date, 12 month
      else Date.add_round_down of document_date, 6 month
    in
    let applied_in_time equals
      match application_date with pattern
      -- Absent: false
      -- Present content applied: applied >= document_date and applied <= deadline
    in
    let payment_met equals
      not money_gift or direct_creditor_transfer or (recipient_transfer and applied_in_time)
    in
    if general_interest_entity
       and registration_years >= 2 and operating_since_creation and accounts_current
       and mandatory_contents and document_date >= delivery_date
       and document_date <= (Date.add_round_down of delivery_date, 1 month)
       and payment_met and purpose_met
    then (Decimal.max of 0.0, (decimal of gift_amount)) * 95%
    else 0.0

  exception ordinary_reduction
  definition nonprofit_reduction_exact
  under condition excluded_entity or real_estate
  consequence equals 0.0

  definition nonprofit_reduction equals money of nonprofit_reduction_exact
```
