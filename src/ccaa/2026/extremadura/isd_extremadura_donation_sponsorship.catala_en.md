> Module Isd_extremadura_donation_sponsorship
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-EX-12 — ISD 2026 · Extremadura · Donaciones · patrocinio deportivo

```catala-metadata
declaration scope ExtremaduraIsdDonationSponsorship:
  input gift_amount content money
  input already_reduced_this_year content money
  input qualifying_extremadura_athlete content boolean
  input excluded_relationship content boolean
  input timely_filing content boolean
  input payment_valid content boolean
  output sponsorship_reduction content money
  output sponsorship_reduction_exact content decimal
```

## Texto legal

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1168-1172 -->

###### Artículo 29. Reducción en las donaciones de dinero para patrocinio a deportistas.

1\. En las donaciones a que se refiere el apartado 2 del artículo 11 quinquies de esta ley, con las excepciones recogidas en el apartado 5, se aplicará una reducción propia de la Comunidad del 100 % de las cantidades donadas con el límite de 2.500 euros anuales por donante.

2\. El disfrute de este beneficio fiscal requiere que los obligados tributarios realicen la presentación de la declaración o autoliquidación del Impuesto en el plazo reglamentariamente establecido.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:551-581 -->

###### Artículo 11 quinquies. Deducción en la cuota íntegra autonómica por donaciones de dinero a entidades culturales, artísticas y para patrocinio a deportistas.

1\. Los contribuyentes con residencia habitual en Extremadura podrán aplicar en la cuota íntegra autonómica una deducción del 20 por 100 de las cantidades donadas durante el ejercicio a entidades con domicilio fiscal en Extremadura que desarrollen en el territorio de la comunidad autónoma alguna de las siguientes actividades:

a) La cinematografía, las artes audiovisuales y las artes multimedia.

b) Las artes escénicas, la música, la danza, el teatro y el circo.

c) Las artes plásticas o bellas artes, la fotografía y el diseño.

d) Ediciones literarias, fonográficas y cinematográficas, en cualquier soporte o formato.

e) Las relacionadas con la investigación, documentación, conservación, restauración, recuperación, difusión y promoción del patrimonio cultural material e inmaterial de Extremadura.

f) El folclore y las tradiciones populares, especialmente la música popular y las danzas tradicionales.

g) Las artes aplicadas como la orfebrería y cerámica artesanal.

2\. También podrán deducir de la cuota íntegra autonómica el 20 por 100 de las cantidades donadas durante el ejercicio con la finalidad de patrocinar a deportistas con domicilio fiscal en Extremadura que se dediquen voluntariamente y de manera habitual a la práctica deportiva de acuerdo con lo establecido en el apartado segundo del artículo 21 de la Ley 39/2022, de 30 de diciembre, del Deporte, o norma que la sustituya.

3\. El importe máximo de las deducciones no podrá superar los 500 euros anuales por contribuyente.

4\. Las donaciones deberán ser puras, simples e irrevocables, formalizarse por escrito y dejar constancia expresa de tal carácter en el documento que recoja la donación.

5\. No dará derecho a la deducción prevista en este artículo las donaciones realizadas por quien tenga la condición de socio, asociado o partícipe de la entidad beneficiaria, o por el cónyuge, pareja de hecho, ascendiente o descendiente de cualquiera de ellos, siempre que tengan una cuota de participación en el capital igual o superior al 50 %, ya sea computada de manera individual o conjunta con su cónyuge, ascendiente o descendiente.

Tampoco dará derecho a la deducción las donaciones realizadas a los deportistas contemplados en el artículo 21.2 de la Ley 39/2022, de 30 de diciembre, del Deporte, cuando se efectúen por quien tenga la condición de cónyuge, pareja de hecho, ascendiente o descendiente del beneficiario.

6\. Las entidades donatarias a las que se refiere el apartado 1 deberán comunicar a la Consejería competente en materia de Hacienda las donaciones percibidas en cada año natural, facilitando el código CNAE de la actividad desarrollada que da derecho a la deducción, así como el nombre, apellidos, número de identificación fiscal de los donantes y el importe donado por cada uno de ellos.

Esta comunicación se efectuará en el mes de enero de cada año a través de la Sede Electrónica de la Junta de Extremadura y se referirá a las donaciones percibidas en el año inmediato anterior.

## Cálculo · ADR 084 §§1 y 3

```catala
# El importe consumido se refiere al mismo donante y año natural.
scope ExtremaduraIsdDonationSponsorship:
  label sponsorship
  definition sponsorship_reduction_exact equals
    let remaining equals Decimal.max of 0.0,
      (2500.0 - (Decimal.max of 0.0, (decimal of already_reduced_this_year))) in
    if qualifying_extremadura_athlete and timely_filing and payment_valid then
      Decimal.min of remaining, (Decimal.max of 0.0, (decimal of gift_amount))
    else 0.0

  exception sponsorship
  definition sponsorship_reduction_exact
  under condition excluded_relationship
  consequence equals 0.0

  definition sponsorship_reduction equals $1.00 * sponsorship_reduction_exact
```
