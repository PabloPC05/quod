###### Artículo 41. Deducción en adquisiciones inter vivos.

1\. En las adquisiciones inter vivos de los sujetos pasivos incluidos en los grupos I y II de parentesco de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se aplicará una deducción del 99 % de la cuota tributaria derivada de las mismas.

Será requisito necesario para la aplicación de esta deducción que la donación o cualquier otro negocio jurídico gratuito e inter vivos se formalice en documento notarial.

Este requisito no se exigirá cuando se trate de la percepción de cantidades por los beneficiarios de contratos de seguros sobre la vida, cuando el contratante sea persona distinta del beneficiario. Tampoco se exigirá cuando la donación sea en metálico, siempre que la entrega se haya realizado mediante transferencia bancaria y, en el plazo de treinta días hábiles desde que se produjo dicha entrega, se presente la correspondiente autoliquidación, acompañada de justificante de la transferencia bancaria y de documento privado en el que se formalice la transmisión y en el que conste la manifestación que se indica en el apartado siguiente del presente artículo.

2\. Cuando el objeto de la donación de cualquier otro negocio jurídico a título gratuito e inter vivos sea metálico o cualquiera de los bienes o derechos contemplados en el artículo 12 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, la deducción solo resultará aplicable cuando el origen de los fondos esté debidamente justificado, siempre que, además, se haya manifestado en el propio documento en que se formalice la transmisión el origen de dichos fondos.

3\. Los efectos tributarios previstos en este artículo serán de aplicación a las personas que, cualesquiera fuera su relación, hayan mantenido una convivencia estable en el mismo domicilio durante, al menos, los quince años inmediatamente anteriores a la fecha de devengo del impuesto, lo que podrá acreditarse por cualquier medio de prueba válido en derecho que lo demuestre de manera inequívoca, sin perjuicio de la posibilidad de comprobación administrativa.

Cuando concurran circunstancias que necesariamente exijan la ruptura o interrupción de la convivencia por el traslado a centros que proporcionan alojamiento y atención asistencial, integral y continuada a personas que, por alguna circunstancia, no pueden permanecer en su hogar, se exigirá que al menos diez de los quince años haya habido una convivencia estable en el mismo domicilio.










```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:
  definition benefit_amount equals $1.00 * (0.99 * decimal of base_amount)

  # Artículo 41.1: «se aplicará una deducción del 99 % de la cuota tributaria derivada» de las adquisiciones inter vivos de sujetos pasivos de los grupos I y II.
  # Proyección de la primera categoría: grupo I. La cuota tributaria es la base_amount indicada por el contrato; el artículo calcula una deducción, no el saldo.
  # Omitido: la pertenencia al grupo I y que la adquisición sea inter vivos no son entradas.
  # Omitidas las condiciones documentales del apartado 1: «se formalice en documento notarial» y sus excepciones, incluida la donación en metálico por transferencia y presentación en plazo de treinta días hábiles.
  # Omitidas las condiciones del apartado 2 para metálico y bienes o derechos del artículo 12 de la Ley 19/1991: origen de fondos justificado y manifestado en el documento.
  # Omitidas las condiciones de convivencia del apartado 3: quince años; o, en las circunstancias allí descritas, al menos diez de los quince años. No son entradas.
  # Remisión: artículo 20.2.a) de la Ley 29/1987; artículo 12 de la Ley 19/1991.
  # Vigencia: el texto aportado indica que la modificación de 2021 entra en vigor el 1 de enero de 2021; no aporta una fecha de vigencia específica para el ejercicio 2026.
  # completed_age y net_wealth no intervienen en la regla porcentual del artículo.
```
