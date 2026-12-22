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
    Decimal.min of (
      $1.00 * (decimal of base_amount * 99 / 100),
      $1.00 * (decimal of base_amount)
    )

  # Proyección de la primera rama: adquirente de los grupos I o II, base liquidable no superior a 300.000 euros.
  # Artículo 30.1: «se aplicará una bonificación del 99 % de la cuota tributaria»; la entrada base_amount no permite conocer la cuota tributaria derivada ni la base liquidable.
  # Por ello no puede calcularse la bonificación monetaria a partir de base_amount, y la expresión anterior no resuelve el artículo.
  # Ramas omitidas: exceso sobre 300.000 euros hasta 600.000 euros, con bonificación del 50 %; límites de 450.000 y 750.000 euros para discapacidad.
  # Faltan grupo de parentesco, discapacidad, base liquidable, cuota tributaria, eventual tipo medio efectivo y valor íntegro adquirido.
  # También faltan los hechos de acumulación, formalización pública, naturaleza y medio de entrega, justificación del origen de fondos, incompatibilidad con la reducción del artículo 28 y presentación en plazo.
  # Artículo 30.2 remite a las reglas de acumulación del artículo 30 de la Ley 29/1987; apartado 5 remite al artículo 28 del texto refundido extremeño.
  # Vigencia: la disposición final 2.22 de la Ley 2/2026, de 3 de agosto, modifica el artículo; el texto no permite determinar su aplicación al ejercicio 2026.
  # El texto indica efectos para donaciones desde el 1 de enero de 2022 (disposición final 5 del Decreto-ley 2/2022) y remite a su disposición transitoria única.
  # completed_age y net_wealth no son condiciones de esta bonificación.
```
