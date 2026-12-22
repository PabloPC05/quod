> Module Batch_eemployerpension

# F300-222

`sources/lis_27_2014/2026/BOE-A-2014-12328.md:2122-2129`

###### Artículo 38 ter. Deducción por contribuciones empresariales a sistemas de previsión social empresarial.

El sujeto pasivo podrá practicar una deducción en la cuota íntegra del 10 por ciento de las contribuciones empresariales imputadas a favor de los trabajadores con retribuciones brutas anuales inferiores a 27.000 euros, siempre que tales contribuciones se realicen a planes de pensiones de empleo, a planes de previsión social empresarial, a planes de pensiones regulados en la Directiva (UE) 2016/2341 del Parlamento Europeo y del Consejo, de 14 de diciembre de 2016, relativa a las actividades y la supervisión de los fondos de pensiones de empleo y a mutualidades de previsión social que actúen como instrumento de previsión social de los que sea promotor el sujeto pasivo.

Cuando se trate de trabajadores con retribuciones brutas anuales iguales o superiores a 27.000 euros, la deducción prevista en el párrafo anterior se aplicará sobre la parte proporcional de las contribuciones empresariales que correspondan al importe de la retribución bruta anual reseñado en dicho párrafo.

    > <small>Se añade por la disposición final 5 de la Ley 12/2022, de 30 de junio. [Ref. BOE-A-2022-10852#df-5](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-10852)</small>

```catala-metadata
declaration scope BatchEEmployerPension:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchEEmployerPension:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.10000000)) else $0
```
