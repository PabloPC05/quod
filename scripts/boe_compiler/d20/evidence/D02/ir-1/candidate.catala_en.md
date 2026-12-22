###### Artículo 9 bis. Deducciones.

Será de aplicación una deducción del 100 % de la parte de la cuota íntegra del impuesto que, de forma proporcional, corresponda al valor de las acciones o participaciones en Empresas Emergentes de la Comunitat Valenciana, así como al valor de los préstamos concedidos a favor de estas.

Las acciones deberán permanecer en el patrimonio de las personas contribuyentes durante un período mínimo de tres años.

En el caso de operaciones de financiación, el plazo de vencimiento del préstamo deberá ser igual o superior a tres años, y no podrá amortizarse más del 40 % anual del importe del principal.





```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:
  definition benefit_amount equals $1.00 * ((((decimal of base_amount)) * 1.0))
```
