> Module Batch_erentalincomerelief

# F300-224

`sources/lis_27_2014/2026/BOE-A-2014-12328.md:2374-2391`

###### Artículo 49. Bonificaciones.

1\. Tendrá una bonificación del 40 por ciento la parte de cuota íntegra que corresponda a las rentas derivadas del arrendamiento de viviendas que cumplan los requisitos del artículo anterior.

La bonificación prevista en este apartado resultará incompatible, en relación con las rentas bonificadas, con la reserva de capitalización prevista en el artículo 25 de esta Ley.

2\. La renta que se bonifica derivada del arrendamiento estará integrada para cada vivienda por el ingreso íntegro obtenido, minorado en los gastos fiscalmente deducibles directamente relacionados con la obtención de dicho ingreso y en la parte de los gastos generales que correspondan proporcionalmente al citado ingreso.

Tratándose de viviendas que hayan sido adquiridas en virtud de los contratos de arrendamiento financiero a los que se refiere el Capítulo XII del Título VII de esta Ley, para calcular la renta que se bonifica no se tendrán en cuenta las correcciones derivadas de la aplicación del citado régimen especial.

3\. En el caso de dividendos o participaciones en beneficios distribuidos con cargo a las rentas a las que haya resultado de aplicación la bonificación prevista en el apartado 1 anterior, la exención prevista en el artículo 21 de esta Ley se aplicará sobre 50 por ciento de su importe. No serán objeto de eliminación dichos dividendos o participaciones en beneficios cuando la entidad tribute en el régimen de consolidación fiscal. A estos efectos, se considerará que el primer beneficio distribuido procede de rentas no bonificadas.

En el caso de rentas derivadas de la transmisión de participaciones en el capital de entidades que hayan aplicado este régimen fiscal, se aplicarán las reglas generales de este Impuesto. No obstante, en caso de que proceda la aplicación del artículo 21 de esta Ley, la parte de la renta que se corresponda con reservas procedentes de beneficios no distribuidos bonificados, tendrá derecho a la exención prevista en el mismo sobre el 50 por ciento de dichas reservas. No serán objeto de eliminación dichas rentas cuando la transmisión corresponda a una operación interna dentro de un grupo fiscal.

    > <small>Se modifica el apartado 1, con efectos para los períodos impositivos que se inicien a partir de 1 de enero de 2022, por el art. 61.4 de la Ley 22/2021, de 28 de diciembre. [Ref. BOE-A-2021-21653#a6-3](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-21653)</small>

### CAPÍTULO IV. Sociedades y fondos de capital-riesgo y sociedades de desarrollo industrial regional

```catala-metadata
declaration scope BatchERentalIncomeRelief:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchERentalIncomeRelief:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.40000000)) else $0
```
