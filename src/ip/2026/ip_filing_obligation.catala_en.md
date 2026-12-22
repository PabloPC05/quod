> Module Ip_filing_obligation

Uno. Los sujetos pasivos están obligados a presentar declaración, a practicar autoliquidación y, en su caso, a ingresar la deuda tributaria en el lugar, forma y plazos que se determinen por el titular del Ministerio de Economía y Hacienda.

Dos. El pago de la deuda tributaria podrá realizarse mediante entrega de bienes integrantes del patrimonio histórico español que estén inscritos en el Inventario General de Bienes Muebles o en el Registro General de Bienes de Interés Cultural, de acuerdo con lo dispuesto en el artículo 73 de la Ley 16/1985, de 25 de junio, del Patrimonio Histórico Español.

Están obligados a presentar declaración los sujetos pasivos cuya cuota tributaria, determinada de acuerdo con las normas reguladoras del Impuesto y una vez aplicadas las deducciones o bonificaciones que procedieren, resulte a ingresar, o cuando, no dándose esta circunstancia, el valor de sus bienes o derechos, determinado de acuerdo con las normas reguladoras del impuesto, resulte superior a 2.000.000 euros.

```catala-metadata
# Arts. 36 y 37 de la Ley 19/1991: autoliquidación y personas obligadas a presentar declaración. Hay
# obligación si la cuota tributaria resulta a ingresar o si el valor de los bienes y derechos supera
# 2.000.000 de euros.
declaration scope IpFilingObligation:
  # Art. 37 LIP: la cuota tributaria, «determinada de acuerdo con las normas reguladoras del Impuesto
  # y una vez aplicadas las deducciones o bonificaciones que procedieren».
  input net_gross_tax content money
  input deductions_and_bonuses_amount content money
  # Art. 37 LIP: «o cuando, no dándose esta circunstancia, el valor de sus bienes o derechos [...]
  # resulte superior a 2.000.000 euros».
  input assets_and_rights_value content money
  output filing_obligation content boolean
  output tax_due content money

```

```catala
scope IpFilingObligation:
  definition tax_due equals
    Money.max of ($0, net_gross_tax - deductions_and_bonuses_amount)
  definition filing_obligation equals
    (tax_due > $0) or (assets_and_rights_value > $2,000,000.00)
```
