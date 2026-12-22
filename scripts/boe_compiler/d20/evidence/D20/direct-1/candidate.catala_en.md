###### Artículo 642-6. Bonificación por adquisición de la vivienda habitual para jóvenes.

Puede disfrutar de una bonificación del 100 % de la cuota gradual de la modalidad de actos jurídicos documentados la escritura pública que documente la transmisión de un inmueble que deba constituir la vivienda habitual del sujeto pasivo, si en la fecha de devengo del impuesto este tiene treinta y cinco años o menos, siempre que la suma de las bases imponibles general y del ahorro, menos el mínimo personal y familiar, en su última declaración del impuesto sobre la renta de las personas físicas no exceda los 36.000 euros.

Para la aplicación de esta bonificación se debe estar a lo que establecen los apartados 2 y 3 del artículo 641-5.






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
    if completed_age <= 35 then
      $1.00 * (decimal of base_amount)
    else
      $1.00 * (0.00)

  # Artículo 642-6: “bonificación del 100 % de la cuota gradual”.
  # base_amount representa esa cuota; el texto no establece un límite monetario propio.
  # La edad se aplica en la fecha de devengo: “treinta y cinco años o menos”.
  # Omisión: falta la suma de las bases imponibles general y del ahorro menos el mínimo personal y familiar de la última declaración del IRPF.
  # El umbral es 36.000 euros; net_wealth no permite determinar ese requisito.
  # También faltan los hechos de que exista escritura pública de transmisión, que el inmueble deba constituir la vivienda habitual y que se cumplan los apartados 2 y 3 del artículo 641-5.
  # Remisión: “apartados 2 y 3 del artículo 641-5”; su contenido no consta en el artículo proporcionado.
  # Vigencia: añadida por el art. 5.9 del Decreto-ley 5/2025, de 25 de marzo; entra en vigor el 27 de junio de 2025, según la disposición final 2.2.
```
