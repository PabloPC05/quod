> Module Navarre_income_individualization

## Catala-metadata congelada

```catala-metadata
declaration scope NavarreEmploymentIndividualization:
  # Art. 19: los rendimientos del trabajo se atribuyen a quien generó el derecho.
  input employment_income_amount content money
  # Art. 14.2.a): las prestaciones se atribuyen a quien las tiene reconocidas.
  input benefit_holder_is_taxpayer content boolean
  output individual_employment_income content money

declaration scope NavarreCapitalIndividualization:
  # Art. 23: los rendimientos del capital se atribuyen a los titulares de los bienes o
  # derechos (art. 7.º de la Ley Foral 13/1992 del Impuesto sobre el Patrimonio).
  input capital_income_amount content money
  input ownership_share content decimal
  output individual_capital_income content money

declaration scope NavarrePatrimonialIndividualization:
  # Art. 46: los incrementos y disminuciones se atribuyen por la titularidad de los bienes.
  input capital_variation_amount content money
  input taxpayer_ownership_share content decimal
  # Art. 46: los incrementos no justificados, por la titularidad en que se manifiesten.
  input unjustified_increase_amount content money
  output individual_capital_variation content money
```

```catala
scope NavarreEmploymentIndividualization:
  definition individual_employment_income equals
    if benefit_holder_is_taxpayer then employment_income_amount else $0.00

scope NavarreCapitalIndividualization:
  definition individual_capital_income equals
    money of ((decimal of capital_income_amount) * ownership_share)

scope NavarrePatrimonialIndividualization:
  definition individual_capital_variation equals
    money of (((decimal of capital_variation_amount) * taxpayer_ownership_share)
      + (decimal of unjustified_increase_amount))
```

## Texto legal literal (fuente fijada)

###### Artículo 19. Individualización de los rendimientos del trabajo.

Los rendimientos del trabajo se atribuirán exclusivamente a quien haya generado el derecho a su percepción. No obstante, las prestaciones a que se refiere el artículo 14.2.a) de esta Ley Foral se atribuirán a las personas físicas en cuyo favor estén reconocidas.

###### Artículo 23. Individualización de los rendimientos del capital.

Los rendimientos del capital se atribuirán a los sujetos pasivos que, según lo previsto en el artículo 7.º de la Ley Foral 13/1992, de 19 de noviembre, del Impuesto sobre el Patrimonio, sean titulares de los elementos patrimoniales, bienes o derechos de que provengan dichos rendimientos.

###### Artículo 46. Individualización de los incrementos y disminuciones patrimoniales.

Los incrementos y disminuciones de patrimonio se considerarán obtenidos por los sujetos pasivos que, según lo previsto en el artículo 7.º de la Ley Foral 13/1992, de 19 de noviembre, del Impuesto sobre el Patrimonio, sean titulares de los bienes, derechos y demás elementos patrimoniales de que provengan.

Los incrementos de patrimonio no justificados se atribuirán en función de la titularidad de los bienes o derechos en que se manifiesten.

Las adquisiciones de bienes y derechos que no se deriven de una transmisión previa, como las ganancias en el juego, se considerarán incrementos de patrimonio de la persona a quien corresponda el derecho a su obtención o que las haya ganado directamente.
