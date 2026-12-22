###### Artículo 15 bis. Bonificación general.

Con posterioridad a las deducciones y bonificaciones reguladas por la normativa del Estado se aplicará, sobre la cuota resultante, una bonificación autonómica del 100 por 100 de dicha cuota si esta es positiva.





```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:

  # Proyección para una cuota resultante positiva, que se toma como base_amount.
  # Artículo 15 bis: «sobre la cuota resultante, una bonificación autonómica del 100 por 100 de dicha cuota si esta es positiva».
  # El artículo no establece una regla general porcentual distinta ni reglas por categorías.
  # Omitido: la rama de cuota no positiva; no se puede determinar la cuota resultante ni su signo a partir de las entradas.
  # Hecho adicional necesario: conocer que la cuota resultante es positiva y su importe.
  # Vigencia: surte efectos desde el 1 de enero de 2023 (disposición final 3.1 del Decreto-ley 4/2023).
  # Remisión: deducciones y bonificaciones reguladas por la normativa del Estado, aplicadas con anterioridad.
  definition benefit_amount equals $1.00 * (decimal of base_amount)
```
