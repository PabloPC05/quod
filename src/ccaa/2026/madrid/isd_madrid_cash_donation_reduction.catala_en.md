> Module Isd_madrid_cash_donation_reduction
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

```catala-metadata
# Art. 22 bis del Decreto Legislativo 1/2010 (Madrid): reducción propia del 100 por cien de las
# donaciones en metálico destinadas a vivienda habitual, a acciones o participaciones del art. 15
# o a una actividad económica del donatario, con el límite de 250.000 euros. Es reducción propia
# de la Comunidad en el sentido del art. 48.1.a) de la Ley 22/2009: se aplica después de las
# estatales y no sustituye a ninguna, y se declara con el título que le da el propio texto.
declaration scope IsdMadridCashDonationReduction:
  # Art. 22 bis.Uno: «una reducción del 100 por cien de la donación recibida, con el límite máximo
  # de 250.000 euros». El importe donado es el valor de los bienes adquiridos del art. 9.1.b) de
  # la Ley 29/1987, que la donación en metálico no minora con cargas ni deudas.
  input donation_amount content money
  # Art. 22 bis.Uno: «en las que el donatario esté incluido en los grupos I o II de parentesco de
  # los previstos en el artículo 20.2.a) [...] o sea un colateral de segundo grado por
  # consanguinidad del donante». El colateral de segundo grado es un grupo III del art. 20.2.a):
  # el texto lo admite por su grado y no por su grupo, y por eso entra como hecho aparte.
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input donee_is_second_degree_collateral_by_consanguinity content boolean
  # Art. 22 bis.Uno, párrafo segundo: «se computarán todas las donaciones efectuadas por el mismo
  # donante al mismo donatario en los tres años anteriores al momento del devengo [...] de forma
  # que no podrá superarse el límite de reducción establecido por el conjunto de todas las
  # donaciones computables».
  input previous_reductions_to_same_donee_amount content money
  # Art. 22 bis.Dos: el importe donado debe destinarse «en el plazo de un año desde la donación» a
  # la adquisición de vivienda habitual, de acciones y participaciones del art. 15 o de bienes,
  # servicios y derechos afectos a una empresa individual o negocio profesional del donatario.
  input donation_destined_to_eligible_purpose_within_one_year content boolean
  # Art. 22 bis.Tres: «en el documento en que se formalice la donación deberá manifestarse el
  # destino de las cantidades donadas», y la donación debe formalizarse en documento público
  # cuando su base imponible supere 10.000 euros.
  input destination_manifested_in_donation_deed content boolean
  input donation_formalized_in_public_deed content boolean
  # Art. 22 bis.Tres, párrafo tercero: «no será aplicable la reducción cuando la formalización en
  # documento público se realice con posterioridad a la finalización del correspondiente periodo
  # voluntario de declaración».
  input public_deed_formalized_after_voluntary_period content boolean
  internal eligible_donee content boolean
  internal formal_requirements_met content boolean
  internal reduction_headroom content money
  output cash_donation_reduction_applies content boolean
  output cash_donation_reduction content money
```

## Texto legal literal

###### Artículo 22 bis. Reducción propia por determinadas donaciones en metálico.

1\. En las donaciones en metálico que cumplan los requisitos establecidos en el presente apartado y en los dos siguientes, en las que el donatario esté incluido en los grupos I o II de parentesco de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, o sea un colateral de segundo grado por consanguinidad del donante, se podrá aplicar una reducción del 100 por cien de la donación recibida, con el límite máximo de 250.000 euros.

A efectos de la aplicación del límite indicado en el párrafo anterior, se computarán todas las donaciones efectuadas por el mismo donante al mismo donatario en los tres años anteriores al momento del devengo, siempre que se destinen a los fines indicados en el apartado 2, de forma que no podrá superarse el límite de reducción establecido por el conjunto de todas las donaciones computables.

2\. La reducción prevista en el apartado anterior se aplicará sobre las donaciones en metálico en las que el importe donado se destine por el donatario, en el plazo de un año desde la donación, a uno de los siguientes fines:

a) La adquisición de una vivienda que tenga la consideración de habitual.

A tal efecto, se considerará vivienda habitual la que se ajusta a la definición y requisitos establecidos en la disposición adicional vigésima tercera de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, y en su normativa de desarrollo, en su redacción vigente desde el 1 de enero de 2013.

b) La adquisición de acciones y participaciones sociales como consecuencia de acuerdos de constitución o de ampliación de capital de entidades que revistan la forma de Sociedad Anónima, Sociedad Anónima Laboral, Sociedad de Responsabilidad Limitada, Sociedad de Responsabilidad Limitada Laboral y Sociedad Cooperativa, en las condiciones a que se refiere el artículo 15 de esta ley.

c) La adquisición bienes, servicios y derechos que se afecten al desarrollo de una empresa individual o de un negocio profesional del donatario.

3\. En el documento en que se formalice la donación deberá manifestarse el destino de las cantidades donadas.

Será requisito necesario para la aplicación de esta reducción que la donación se formalice en documento público cuando su base imponible sea superior a 10.000 euros o su contravalor en moneda extranjera. A estos efectos, se computarán todas las donaciones efectuadas por el mismo donante al mismo donatario en los tres años anteriores al momento del devengo.

En los supuestos de elevación a público de documentos privados que documenten la donación no será aplicable la reducción cuando la formalización en documento público se realice con posterioridad a la finalización del correspondiente periodo voluntario de declaración.

4\. En el caso en que las cantidades donadas no llegasen a destinarse a los fines indicados en el plazo establecido, el donatario deberá presentar, en el plazo de un mes desde que se produzca el incumplimiento, una autoliquidación complementaria sin aplicación de la reducción contenida en este artículo e incluyendo los correspondientes intereses de demora.

La misma obligación tendrá quien recibe la donación para la adquisición de vivienda habitual en el caso de que la vivienda adquirida no llegue a habitarse efectivamente en el plazo de 12 meses desde su adquisición o construcción o no se habite efectivamente durante un plazo mínimo continuado de tres años, salvo que concurran las circunstancias indicadas en la disposición adicional vigésima tercera de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, y en su normativa de desarrollo, en su redacción vigente desde el 1 de enero de 2013.

La reducción será aplicable, exclusivamente, sobre la parte que proporcionalmente corresponda a los bienes y derechos declarados por el sujeto pasivo, considerándose como tales a los que se encuentren incluidos de forma completa en una autoliquidación o declaración presentada dentro del plazo voluntario o fuera de este sin que se haya efectuado un requerimiento previo de la Administración tributaria.

```catala
scope IsdMadridCashDonationReduction:
  definition eligible_donee equals
    relationship_group = GroupI
    or relationship_group = GroupII
    or donee_is_second_degree_collateral_by_consanguinity

  definition formal_requirements_met equals
    destination_manifested_in_donation_deed
    and (((Money.max of $0.00, donation_amount)
        + (Money.max of $0.00, previous_reductions_to_same_donee_amount)) <= $10,000.00
      or (donation_formalized_in_public_deed
        and not public_deed_formalized_after_voluntary_period))

  definition reduction_headroom equals
    Money.max of $0.00, ($250,000.00 - (Money.max of $0.00, previous_reductions_to_same_donee_amount))

  definition cash_donation_reduction_applies equals
    eligible_donee
    and donation_destined_to_eligible_purpose_within_one_year
    and formal_requirements_met

  definition cash_donation_reduction equals
    if cash_donation_reduction_applies then
      Money.min of (Money.max of $0.00, donation_amount), reduction_headroom
    else $0.00
```
