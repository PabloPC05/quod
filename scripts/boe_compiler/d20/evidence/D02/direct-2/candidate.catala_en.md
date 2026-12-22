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
  definition benefit_amount equals $1.00 * (Decimal.mul of (decimal of base_amount, 1.00))

  # Regla porcentual general: «deducción del 100 % de la parte de la cuota íntegra del impuesto que, de forma proporcional, corresponda» al valor de las acciones o participaciones en Empresas Emergentes de la Comunitat Valenciana.
  # Proyección de la primera categoría en orden de lectura, para un beneficiario de esa categoría. base_amount representa la magnitud monetaria a la que se aplica el beneficio antes de límites propios; el artículo no establece otro límite cuantitativo para esta rama.
  # Rama omitida: préstamos concedidos a favor de esas empresas; el plazo debe ser «igual o superior a tres años» y «no podrá amortizarse más del 40 % anual del importe del principal». Esos hechos no se expresan con las entradas.
  # Hecho adicional no disponible para acciones: que permanezcan en el patrimonio «durante un período mínimo de tres años».
  # completed_age y net_wealth no inciden en la regla del artículo.
  # Vigencia: el texto indica que se modifica por el art. 82.2 de la Ley 3/2026, de 29 de junio, y que se añade por el art. 65.2 del Decreto-ley 14/2025, de 26 de diciembre; no especifica aquí la fecha de efectos.
  # Remisiones: BOE-A-2026-15683 y DOGV-r-2025-90320.
```
