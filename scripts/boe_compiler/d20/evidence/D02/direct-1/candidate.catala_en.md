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
  definition benefit_amount equals $1.00 * (Decimal.min of (decimal of base_amount, decimal of base_amount))

  # Regla general: «deducción del 100 % de la parte de la cuota íntegra del impuesto que, de forma proporcional, corresponda» a los valores indicados.
  # Se proyecta la primera categoría en orden de lectura: acciones o participaciones en Empresas Emergentes de la Comunitat Valenciana.
  # base_amount representa la parte proporcional de la cuota íntegra a la que se aplica el beneficio; el artículo no permite calcular esa parte con las entradas disponibles.
  # Rama omitida: préstamos concedidos a favor de esas empresas. Faltan plazo de vencimiento y datos sobre amortización del principal; el texto exige vencimiento «igual o superior a tres años» y que «no podrá amortizarse más del 40 % anual».
  # Hecho adicional para acciones: que permanezcan en el patrimonio «durante un período mínimo de tres años».
  # Vigencia: el texto indica modificación por el art. 82.2 de la Ley 3/2026, de 29 de junio, y adición por el art. 65.2 del Decreto-ley 14/2025, de 26 de diciembre; no especifica aquí la fecha de efectos.
  # Remisiones: BOE-A-2026-15683 y DOGV-r-2025-90320.
  # completed_age y net_wealth no tienen efecto en la regla transcrita.
```
