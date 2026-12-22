> Module Batch_areductionandaluciaart33

# F300-005

`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md:760-785`

###### Artículo 33. Reducción propia por la donación de vivienda habitual a descendientes.

1\. Los donatarios que reciban el pleno dominio de un inmueble de sus ascendientes, o de las personas equiparadas a éstos de acuerdo con lo establecido en el artículo 26, podrán aplicar una reducción propia del 99% del importe de la base imponible del impuesto, siempre que concurran los siguientes requisitos:

a) Que el donatario cumpla alguna de las siguientes condiciones:

1.ª Ser menor de 35 años.

2.ª Tener la consideración de persona con discapacidad.

3.ª Tener la consideración de víctima de violencia doméstica.

4.ª Tener la consideración de víctima del terrorismo o persona afectada.

b) Que el patrimonio preexistente del donatario esté comprendido en el primer tramo de la escala establecida por el artículo 22 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones.

c) Que el inmueble adquirido se destine a vivienda habitual del donatario.

d) El donatario ha de mantener la vivienda habitual durante los 3 años siguientes a la fecha de su adquisición.

e) Que se haga constar en la escritura pública en la que se formalice la donación que el inmueble se destine a constituir la vivienda habitual para el donatario y el compromiso de mantenimiento a que se refiere la letra anterior.

2\. La base máxima de la reducción será 150.000 euros, con carácter general. No obstante, cuando el donatario tenga la consideración de persona con discapacidad, la base de la reducción no podrá exceder de 250.000 euros.

En el caso de dos o más donaciones provenientes del mismo o de diferentes donantes cotitulares de la vivienda donada, la base de la reducción no podrá exceder del límite anteriormente señalado.

```catala-metadata
declaration scope BatchAReductionAndaluciaArt33:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchAReductionAndaluciaArt33:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
