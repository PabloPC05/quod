> Module Batch_areductionaragonart1313

# F300-010

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1059-1092`

###### Artículo 131-3. Reducción por la adquisición *mortis causa* de empresa individual o negocio profesional.

1\. Con el carácter de reducción propia de la Comunidad Autónoma de Aragón, en las adquisiciones *mortis causa* que correspondan al cónyuge o descendientes de la persona fallecida en las que estuviese incluido el valor de una empresa individual o de un negocio profesional o el valor de derechos de usufructo sobre los mismos, para obtener la base liquidable se aplicará una reducción del 99 por 100 del valor neto que, incluido en la base imponible, corresponda proporcionalmente al valor de los citados bienes o derechos.

2\. Para la aplicación de esta reducción se observarán los siguientes requisitos y condiciones:

a) Los citados bienes o derechos deberán haber estado exentos, conforme al punto Uno, apartado Ocho, del artículo 4 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, en cualquiera de los dos años naturales anteriores al fallecimiento.

b) La reducción estará condicionada a que alguno de los causahabientes beneficiados mantenga la afectación de los bienes y derechos recibidos a una actividad económica durante los cinco años siguientes al fallecimiento del causante, salvo que el adquirente que realizase la afectación falleciese dentro de ese plazo. No obstante, no se perderá la reducción si, en ese plazo, los bienes o derechos sobre la empresa o el negocio se aportan a una sociedad y las participaciones, o los derechos sobre las mismas, recibidas a cambio cumplen los requisitos de la exención del artículo mencionado en la letra anterior durante el plazo antes señalado, o se transmiten a otro causahabiente que se haya beneficiado, o hubiera podido beneficiarse, de la reducción, quien deberá asimismo mantener la afectación de los bienes y derechos recibidos durante el plazo que se hubiera establecido para la primera transmisión.

3\. En el supuesto de que no existan descendientes, la reducción será de aplicación a las adquisiciones por ascendientes y colaterales, hasta el tercer grado, con los mismos requisitos y condiciones del apartado anterior.

4\. Esta reducción es incompatible con la contemplada en el artículo 20.2.c) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones. La opción por una de estas reducciones, que deberá efectuarse dentro del plazo de presentación de la autoliquidación correspondiente al fallecimiento del causante, determinará la inaplicabilidad de la otra.

    > <small>Se modifica por el art. único.2 de la Ley 3/2025, de 27 de junio de 2025. [Ref. BOE-A-2025-14790](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-14790)</small>

    > <small>Se modifica por el art. único.2 de la Ley 10/2018, de 6 de septiembre. [Ref. BOE-A-2018-14114](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-14114)</small>

    > <small>Se modifica por el art. 3.1 de la Ley 14/2014, de 30 de diciembre. [Ref. BOE-A-2015-950](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-950).</small>

    > <small>Se modifica el apartado 4.b) por el art. 12.2 de la Ley 3/2012, de 8 de marzo. [Ref. BOE-A-2012-5203](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-5203).</small>

    > <small>Se añade el segundo párrafo al apartado 3 por el art. 3.1 de la Ley 12/2010, de 29 de diciembre. [Ref. BOE-A-2011-3639](https://www.boe.es/buscar/doc.php?id=BOE-A-2011-3639).</small>

    > <small>Se modifica por el art. 3.1 de la Ley 11/2008, de 29 de diciembre. [Ref. BOE-A-2009-1542](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-1542).</small>

    > <small>Téngase en cuenta que los porcentajes de reducción serán del 98% en 2010 y del 99% en 2011, según establece el art. 3.2 de la citada ley.</small>

    > <small>Se modifica por el art. 3.1 de la Ley 8/2007, de 29 de diciembre. [Ref. BOE-A-2008-3309](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-3309).</small>

    > <small>Téngase en cuenta que los porcentajes de reducción serán del 97% en el año 2009, del 98% en 2010 y del 99% en 2011, según establece el art. 3.5 de la citada ley.</small>

    > <small>Se modifica el apartado 3.b) por el art. 1 de la Ley 19/2006, de 29 de diciembre. [Ref. BOE-A-2007-4735](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-4735).</small>

```catala-metadata
declaration scope BatchAReductionAragonArt1313:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchAReductionAragonArt1313:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
