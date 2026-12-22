###### Artículo 30. Bonificación en la cuota en las adquisiciones inter vivos.

1\. En las adquisiciones inter vivos de los sujetos pasivos incluidos en los grupos I y II de parentesco de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se aplicará una bonificación del 99 % de la cuota tributaria derivada de las mismas si la base liquidable es inferior o igual a 300.000 euros.

La bonificación será del 50 % para la parte de base liquidable que supere los 300.000 euros con el límite de 600.000 euros.

No obstante, cuando el donatario tenga la consideración legal de persona con discapacidad los límites establecidos anteriormente se incrementarán hasta 450.000 euros y 750.000 euros, respectivamente.

Cuando la base imponible sea superior a 10.000 euros será requisito necesario para la aplicación de esta bonificación que la donación se formalice en documento público, salvo que las cantidades donadas deriven de un contrato de seguro. A estos efectos, se computarán todos los negocios jurídicos gratuitos e inter vivos efectuados por el mismo donante al mismo donatario en los tres años anteriores al momento del devengo.

2\. En el caso de donaciones y demás transmisiones inter vivos equiparables, que se realicen de forma sucesiva, se estará a las reglas sobre acumulación de donaciones previstas en el artículo 30 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, a efectos de la determinación del porcentaje de bonificación aplicable.

3\. En los supuestos en que proceda la aplicación del tipo medio efectivo de gravamen, por desmembración de dominio o acumulación de donaciones, el límite de 300.000 euros y 600.000 euros contemplado en el apartado 1 anterior estará referido al valor íntegro de los bienes que sean objeto de adquisición. El mismo criterio resultará de aplicación para las donaciones efectuadas a favor de personas con discapacidad.

4\. Cuando la donación sea en metálico o en cualquiera de los bienes o derechos contemplados en el artículo 12 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, la bonificación solo resultará aplicable cuando la entrega se haya realizado mediante transferencia bancaria, tarjeta de crédito o débito, cheque nominativo o ingreso en cuenta en entidad de crédito y siempre que, en el plazo de un mes desde que se produjo dicha entrega, se presente la correspondiente declaración o autoliquidación, acompañada del justificante bancario de entrega y del documento, público o privado, en el que se formalice la transmisión.

Será requisito necesario para la aplicación de la bonificación que el origen de los fondos donados esté debidamente justificado y que se haga constar, expresamente, en el documento en que se formalice la donación.

5\. Esta bonificación será incompatible con la reducción establecida en el artículo 28 del Texto Refundido de las disposiciones legales de la Comunidad Autónoma de Extremadura en materia de tributos cedidos por el Estado, aprobado por Decreto Legislativo 1/2018, de 10 de abril.

6\. El disfrute de este beneficio fiscal requiere que los obligados tributarios realicen la presentación de la declaración o autoliquidación del impuesto en el plazo legalmente establecido.







```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:

  definition benefit_amount equals
    $1.00 * (
      decimal of base_amount * 99 / 100
    )

  # Proyección: beneficiario de los grupos I o II, con base liquidable <= 300.000 euros.
  # Art. 30.1: «bonificación del 99 % de la cuota tributaria». base_amount no identifica la cuota tributaria ni la base liquidable; esta proyección solo puede calcularse si base_amount representa la cuota tributaria pertinente.
  # Omitidas: bonificación del 50 % sobre la parte de base liquidable superior a 300.000 y hasta 600.000 euros; límites de 450.000 y 750.000 euros para personas con discapacidad.
  # Condiciones no expresables con las entradas: grupo de parentesco, discapacidad, base liquidable y cuota tributaria; acumulación de donaciones (art. 30.2); valor íntegro adquirido cuando proceda tipo medio efectivo (art. 30.3); formalización pública para base imponible superior a 10.000 euros, salvo seguro, y cómputo de negocios de los tres años anteriores (art. 30.1); forma de entrega, plazo de un mes y justificantes en los supuestos del apartado 4; origen justificado de los fondos; incompatibilidad con la reducción del art. 28 y presentación dentro del plazo legal (apartados 5 y 6).
  # completed_age y net_wealth no aparecen como condiciones en el artículo.
  # Vigencia: la nota del BOE indica modificación por disposición final 2.22 de la Ley 2/2026, de 3 de agosto; el artículo facilitado no permite determinar qué texto rige durante el ejercicio 2026.
  # La nota indica efectos para la modalidad de donaciones por disposición final 4.3 del Decreto-ley 2/2022; su disposición final 5 establece aplicación a hechos imponibles devengados desde el 1 de enero de 2022. También remite a la disposición transitoria única de dicho Decreto-ley.
```
