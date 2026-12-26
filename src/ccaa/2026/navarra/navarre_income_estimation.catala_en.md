> Module Navarre_income_estimation
> Using Fiscal_types
> Using Fiscal_math

# W2-NA-03 — Estimación de rentas y operaciones vinculadas (arts. 8 y 9)

Estimación de rentas y operaciones vinculadas de los artículos 8 y 9 del texto foral.

Texto legal copiado literalmente de `sources/ccaa/2026/navarra/BON-n-2008-90013.md`. Se omiten únicamente las notas editoriales de consolidación, que no forman parte del articulado.

```catala-metadata
declaration scope NavarreDeemedIncome:
  # Art. 8.1: presunción de retribución por el valor normal en el mercado.
  input declared_consideration content money
  input market_value content money
  # Art. 8.2: préstamos y cesión de capitales propios, al interés legal del último día del
  # período impositivo (dato del llamador: no está en el texto).
  input loan_principal content money
  input legal_interest_rate content decimal
  input loan_accrued_interest content money
  # Art. 9: valoración de operaciones vinculadas conforme al art. 28 de la Ley Foral 26/2016.
  input related_party_transaction_amount content money
  input arm_length_value content money
  internal market_value_difference content decimal
  output deemed_income content money
  output estimated_loan_interest content money
  output related_party_adjustment content money
```

###### Artículo 8. Estimación de rentas.

1\. Se presumirán retribuidas por su valor en el mercado, salvo prueba en contrario, las prestaciones de bienes, derechos o servicios susceptibles de generar rendimientos del trabajo o del capital.

Se entenderá por valor normal en el mercado la contraprestación que se acordaría entre sujetos independientes para tales prestaciones.

2\. No obstante, tratándose de préstamos y, en general, de la cesión a terceros de capitales propios, la contraprestación se estimará aplicando el tipo de interés legal del dinero que se halle en vigor el último día del período impositivo.

3\. En los supuestos de inmuebles destinados a vivienda que estuviesen arrendados, subarrendados o cuyo uso o disfrute hubiera sido cedido, el rendimiento íntegro podrá ser estimado por la Administración tributaria con arreglo a los precios medios de mercado establecidos por el Consejero de Economía y Hacienda mediante Orden Foral.

El sujeto pasivo podrá desvirtuar dicha estimación aportando prueba suficiente.

###### Artículo 9. Operaciones vinculadas.

La valoración de las operaciones vinculadas definidas como tales en el artículo 28 de la Ley Foral 26/2016, de 28 de diciembre, del Impuesto sobre Sociedades, se efectuará conforme a lo previsto en el mencionado artículo.

```catala
scope NavarreDeemedIncome:
  # Art. 8.1: se conserva lo declarado y, si el valor de mercado es mayor, se eleva hasta ese valor.
  definition market_value_difference equals
    (decimal of market_value) - (decimal of declared_consideration)
  definition deemed_income equals
    $1.00 * ((decimal of declared_consideration) + (Decimal.max of 0.00, market_value_difference))

  # Art. 8.2: la renta estimada conserva lo devengado si supera el interés legal.
  definition estimated_loan_interest equals
    Money.max of loan_accrued_interest,
      ($1.00 * ((decimal of loan_principal) * legal_interest_rate))

  # Art. 9 (ADR 075): la valoración de plena competencia llega del llamador, ya determinada
  # conforme al art. 28 de la Ley Foral 26/2016; este scope no formaliza la ley remitida.
  definition related_party_adjustment equals
    $1.00 * ((decimal of arm_length_value) - (decimal of related_party_transaction_amount))
```
