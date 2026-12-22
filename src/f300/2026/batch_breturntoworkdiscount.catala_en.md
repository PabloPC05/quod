> Module Batch_breturntoworkdiscount

# F300-058

`sources/aux/2026/BOE-A-2007-13409.md:1029-1048`

###### Artículo 38 bis. Bonificación a las trabajadoras autónomas que se reincorporen al trabajo en determinados supuestos.

Las trabajadoras incluidas en el Régimen Especial de la Seguridad Social de los Trabajadores por Cuenta Propia o Autónomos o, como trabajadoras por cuenta propia, en el grupo primero de cotización del Régimen Especial de la Seguridad Social de los Trabajadores del Mar, que, habiendo cesado su actividad por nacimiento de hijo o hija, adopción, guarda con fines de adopción, acogimiento y tutela, en los términos legalmente establecidos, vuelvan a realizar una actividad por cuenta propia dentro de los dos años inmediatamente siguientes a la fecha efectiva del cese, tendrán derecho a una bonificación, durante los veinticuatro meses inmediatamente siguientes a la fecha de su reincorporación al trabajo, del 80 por ciento de la cuota por contingencias comunes resultante de aplicar a la base media que tuvieran las trabajadoras en los doce meses anteriores a la fecha en que cesaron en su actividad, el tipo de cotización para contingencias comunes vigente en cada momento, excluido el correspondiente a la incapacidad temporal derivada de dichas contingencias.

En el caso de que la trabajadora lleve menos de 12 meses de alta continuada en el Régimen Especial de la Seguridad Social de Trabajadores por Cuenta Propia o Autónomos antes del cese de la actividad, la base media de cotización se calculará desde la última fecha de alta, siendo el resultado de multiplicar por 30 la cuantía resultante de dividir la suma de las bases de cotización entre el número de días de alta del período de alta continuada.

A efectos del cálculo de esta bonificación, la base media a la que se refiere este artículo se calculará con las bases de cotización, provisionales o definitivas, existentes en el momento de la aplicación inicial de la bonificación, sin que la cuantía de la bonificación sea objeto de modificación como consecuencia de la regularización de las bases de cotización provisionales a la que se refiere el artículo 308.1.c) del texto refundido de la Ley General de la Seguridad Social.

    > <small>Se modifica, con efectos de 1 de enero de 2023, por el art. 3.9 del Real Decreto-ley 13/2022, de 26 de julio, en la redaccion dada por la disposición final 10.7 del Real Decreto-ley 14/2022, de 1 de agosto. [Ref. BOE-A-2022-12925#df-10](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-12925)</small>

    > <small>Se modifica, con efectos de 1 de enero de 2023, por el art. 3.9, del Real Decreto-ley 13/2022, de 26 de julio. [Ref. BOE-A-2022-12482#at](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-12482)</small>

    > <small>Se modifica por el art. 7.8 del Real Decreto-ley 6/2019, de 1 de marzo. [Ref. BOE-A-2019-3244#a7](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-3244)</small>

    > <small>Téngase en cuenta que esta modificación entra en vigor el 1 de abril de 2019, según se establece en la disposición final 2.3 del citado Real Decreto-ley.</small>

    > <small>Se modifica por la disposición final 3.6 del Real Decreto-ley 28/2018, de 28 de diciembre. [Ref. BOE-A-2018-17992#df-3](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-17992)</small>

    > <small>Se añade por el art. 7 de la Ley 6/2017, de 24 de octubre. [Ref. BOE-A-2017-12207#ar-7](https://www.boe.es/buscar/doc.php?id=BOE-A-2017-12207)</small>

```catala-metadata
declaration scope BatchBReturnToWorkDiscount:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchBReturnToWorkDiscount:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.80000000)) else $0
```
