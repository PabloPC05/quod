> Module Isd_andalucia_donation_startup
> Using Isd_state_tariff_and_tax

# W8-AN-05 · ISD 2026 · Andalucía · Donaciones · constitución o ampliación

El historial corresponde al mismo adquirente y destino. El dato de gestión
local comprende dirección y permanencia o dispensa. El cálculo de varias
entregas descuenta lo ya disfrutado sin regularizar operaciones anteriores.

Fuente literal de los artículos y remisiones del contrato (ADR 083 §3).
`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`

###### Artículo 34. Reducción propia por donación de dinero a parientes para la constitución o ampliación de una empresa individual o negocio profesional.

1\. Los donatarios que perciban dinero para la constitución o ampliación de una empresa individual o de un negocio profesional se podrán aplicar una reducción propia del 99% del importe de la base imponible del impuesto, siempre que concurran los siguientes requisitos:

a) Que el donante esté comprendido en los Grupos I, II y III previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, o en los supuestos de equiparaciones recogidos en el artículo 26.

b) Que el importe íntegro de la donación se destine a la constitución o ampliación de una empresa individual o de un negocio profesional.

c) Que la empresa individual o negocio profesional tenga centralizada la gestión administrativa y la dirección de las actividades desarrolladas en el territorio de la Comunidad Autónoma de Andalucía, y que la citada gestión y dirección se mantengan en dicho territorio durante los tres años siguientes a la fecha de la donación, salvo que el donatario falleciera dentro de ese plazo.

d) Que la constitución o ampliación de la empresa individual o del negocio profesional se produzca en el plazo máximo de seis meses desde la fecha de formalización de la donación.

e) Que la donación se formalice en documento público y se haga constar de manera expresa que el dinero donado se destina por parte del donatario exclusivamente a la constitución o ampliación de una empresa individual o negocio profesional que cumpla los requisitos que se prevén en este artículo.

f) Que la empresa individual o negocio profesional no tengan por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4. Ocho.Dos.a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

2\. El importe de la reducción no podrá exceder de 1.000.000 de euros.

En el caso de dos o más donaciones, provenientes del mismo o de diferentes donantes relacionados en el apartado 1 de este artículo, la base de la reducción será el resultado de sumar el importe de todas ellas, sin que pueda exceder del límite anteriormente señalado.

###### Artículo 26. Mejora de las reducciones de la base imponible, coeficientes multiplicadores y bonificaciones de la cuota mediante equiparaciones.

1\. A los efectos establecidos en el apartado 2 de este artículo, se establecen las siguientes equiparaciones:

a) Las parejas o uniones de hecho inscritas en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras administraciones públicas se equipararán a los cónyuges.

b) Las personas objeto de un acogimiento familiar permanente y guarda con fines de adopción se equipararán a los adoptados.

c) Las personas que realicen un acogimiento familiar permanente y guarda con fines de adopción se equipararán a los adoptantes.

Se entiende por acogimiento familiar permanente y guarda con fines de adopción los constituidos con arreglo a la Ley 1/1998, de 20 de abril, de los Derechos y la Atención al Menor o norma que la sustituya y las disposiciones del Código Civil.

2\. Las equiparaciones previstas en el presente artículo se aplicarán a:

a) Las reducciones en la base imponible, coeficientes multiplicadores y bonificaciones en la cuota previstas en el Capítulo III del Título I de la presente Ley.

b) Las reducciones en la base imponible previstas en el artículo 20 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones.

## Interfaz

```catala-metadata
declaration scope IsdAndaluciaStartupGift:
  input donor_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input donation_amount content money
  input multiple_gifts content boolean
  input previous_donations_to_same_donee_amount content money
  input previous_reduction content money
  input fully_applied content boolean
  input local_management_kept content boolean
  input non_passive_business content boolean
  input exclusive_purpose_in_public_document content boolean
  input deed_date content date
  input investment_date content date
  output startup_reduction content money
```

## Cálculo

```catala
scope IsdAndaluciaStartupGift:
  assertion donation_amount >= $0 and previous_donations_to_same_donee_amount >= $0
  assertion previous_reduction >= $0

  label single_gift
  definition startup_reduction equals
    if donor_group != GroupIV and fully_applied and local_management_kept
      and non_passive_business and exclusive_purpose_in_public_document
      and investment_date >= deed_date and investment_date <= (Date.add_round_down of deed_date, 6 month)
    then $1 * (Decimal.min of (decimal of $1,000,000), (99% * (decimal of donation_amount)))
    else $0

  exception single_gift
  definition startup_reduction
  under condition multiple_gifts
  consequence equals
    let total equals (decimal of previous_donations_to_same_donee_amount) + (decimal of donation_amount) in
    let capped_base equals Decimal.min of (decimal of $1,000,000), total in
    if donor_group != GroupIV and fully_applied and local_management_kept
      and non_passive_business and exclusive_purpose_in_public_document
      and investment_date >= deed_date and investment_date <= (Date.add_round_down of deed_date, 6 month)
    then $1 * (Decimal.max of 0.0, (99% * capped_base - (decimal of previous_reduction)))
    else $0
```
