> Module Isd_illes_balears_property_deed

# W8-IB-14 · ISD 2026 · Illes Balears · Valor en escritura por inmueble

Se evalúa un inmueble por llamada. La liquidación conjunta exige que todos
los resultados sean verdaderos (ADR 084 §4). Se compara el límite sin redondear.

```catala-metadata
declaration scope BalearicIslandsIsdPropertyDeed:
  input deed_records_value content boolean
  input declared_value content money
  input certifiable_reference content boolean
  input reference_value content money
  input market_value content money
  output property_compliant content boolean
```

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1567-1573`

###### Artículo 36. Bonificación autonómica en las adquisiciones de sujetos pasivos incluidos en los grupos I y II.

1\. En las adquisiciones por causa de muerte, incluidos los pactos sucesorios, en las que los sujetos pasivos formen parte de los grupos I o II del artículo 21 de este texto refundido, se podrá aplicar una bonificación del 100% sobre la cuota íntegra corregida.

2\. Para poder aplicar esta bonificación, en caso de que se adquieran bienes inmuebles, se consignará, en su caso, en la escritura pública correspondiente el valor de los bienes inmuebles adquiridos, que no podrá superar en cada caso el valor de referencia incrementado en un 20 % o, cuando no exista este valor de referencia o no se pueda certificar por la Dirección General del Catastro, el valor de mercado.

3\. Esta bonificación no eximirá de la obligación de presentar la correspondiente autoliquidación del impuesto.

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1583-1591`

###### Artículo 36 bis. Bonificación autonómica en las adquisiciones de sujetos pasivos incluidos en el grupo III.

1\. A las adquisiciones por causa de muerte, incluidos los pactos sucesorios, en las que los sujetos pasivos sean colaterales de segundo o tercer grado por consanguinidad del causante incluidos en el grupo III del artículo 21 de este texto refundido y no concurran con descendientes o adoptados del causante, o concurran con descendientes o adoptados del causante desheredados, se podrá aplicar una bonificación del 60% sobre la cuota íntegra corregida.

Para el resto de sujetos pasivos del citado grupo III se podrá aplicar una bonificación del 35% sobre la cuota íntegra corregida.

2\. Para poder aplicar esta bonificación, en caso de que se adquieran bienes inmuebles, se consignará, en su caso, en la escritura pública correspondiente el valor de los bienes inmuebles adquiridos, que no podrá superar en cada caso el valor de referencia incrementado en un 20 % o, cuando no exista este valor de referencia o no se pueda certificar por la Dirección General del Catastro, el valor de mercado.

3\. Esta bonificación no eximirá de la obligación de presentar la correspondiente autoliquidación del impuesto.

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1933-1959`

###### Artículo 54. Deducciones autonómicas en las adquisiciones de sujetos incluidos en los grupos I, II y III.

1\. En las adquisiciones lucrativas *inter vivos* en que los sujetos pasivos forman parte de los grupos I o II del artículo 21 de este texto refundido, se podrá aplicar una deducción del 100% sobre la cuota líquida.

2\. En las adquisiciones lucrativas *inter vivos* en que los sujetos pasivos sean colaterales de segundo o tercer grado por consanguinidad del causante incluidos en el grupo III del artículo 21 de este texto refundido, se podrá aplicar una deducción del 60% sobre la cuota líquida.

Para el resto de sujetos pasivos del citado grupo III se podrá aplicar una deducción del 35% sobre la cuota líquida.

3\. Para poder aplicar cualquiera de las deducciones de los apartados anteriores de este artículo, en caso de que se adquieran bienes inmuebles, se consignará en la escritura pública correspondiente el valor de los bienes inmuebles adquiridos, que no podrá superar en cada caso el valor de referencia incrementado en un 20% o, cuando no exista este valor de referencia o no se pueda certificar por la Dirección General del Catastro, el valor de mercado.

En caso de que no se verifique lo que establece el párrafo anterior de este apartado, y únicamente en lo que se refiere a las adquisiciones lucrativas *inter vivos* en las que los sujetos pasivos forman parte de los grupos I o II de este texto refundido, se podrá aplicar una deducción cuyo importe sea el resultado de restar a la cuota líquida la cuantía derivada de multiplicar la base liquidable por un tipo porcentual T del 7%. Es decir:

Da = CL - (BL × T), donde:

Da: deducción autonómica.

CL: cuota líquida.

BL: base liquidable.

T: 0,07.

Cuando el resultado de multiplicar la base liquidable por T sea superior al importe de la cuota líquida, la cuantía de la deducción será igual a cero.

4\. Cuando la adquisición sea en metálico o en cualquiera de los fondos, cuentas o depósitos previstos en el artículo 12 de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio, las deducciones autonómicas reguladas en este artículo solo serán aplicables cuando el origen de los fondos esté debidamente justificado, siempre que, además, la adquisición se documente en escritura pública donde conste el origen de los fondos.

5\. El derecho a aplicar cualquier de las deducciones reguladas en este artículo no exime en ningún caso de la obligación de presentar la autoliquidación del impuesto correspondiente.

## Cálculo

```catala
scope BalearicIslandsIsdPropertyDeed:
  label market
  definition property_compliant equals
    deed_records_value and declared_value >= $0 and declared_value <= market_value

  exception market
  definition property_compliant
  under condition certifiable_reference
  consequence equals
    deed_records_value and declared_value >= $0
    and (decimal of declared_value) <= (decimal of reference_value) * 120%
```
