> Module Navarre_double_taxation_deduction

# Ley Foral del IRPF de Navarra, Deducción por doble imposición internacional (art. 67)

Módulo de la cadena foral de Navarra para el ticket `W2-NA-39`. Los importes de entrada que corresponden a módulos de otros tickets se reciben como `input` conforme a la interfaz congelada.

## El `scope` del ticket

La `catala-metadata` está congelada en `docs/wave2_backlog/navarra.json`, ticket `W2-NA-39`, con SHA-256 `3252650a95e7782c1fd4a317b0f80bc9962fed108c6ed82f6d1c9522675bcd8b`. Se reproduce completa, sin cambios.

```catala-metadata
declaration scope NavarreDoubleTaxationDeduction:
  # Art. 67.1.a): impuesto efectivamente satisfecho en el extranjero.
  input foreign_tax_paid content money
  # Art. 67.1.b) y 67.2: tipo medio efectivo de gravamen sobre la parte de base liquidable
  # correspondiente a las rentas gravadas en el extranjero, diferenciando la parte general y la
  # especial del ahorro.
  input net_tax_liability content money
  input general_taxable_base content money
  input savings_taxable_base content money
  input foreign_income_general content money
  input foreign_income_savings content money
  internal effective_rate content optional of decimal
  output double_taxation_deduction content money
  # Art. 67.2: el tipo se expresa con dos decimales de porcentaje, como fracción en [0, 1].
  output effective_average_tax_rate content optional of decimal
```

## Texto legal literal

Fuente fijada: `sources/ccaa/2026/navarra/BON-n-2008-90013.md`.

###### Artículo 67. Deducción por doble imposición internacional.

1\. Cuando entre las rentas del sujeto pasivo figuren rendimientos, o incrementos de patrimonio obtenidos y gravados en el extranjero, se deducirá de la cuota líquida la menor de las cantidades siguientes:

a) El importe efectivo de lo satisfecho en el extranjero por razón de un impuesto de naturaleza idéntica o análoga a este Impuesto o al Impuesto sobre la Renta de no Residentes sobre dichos rendimientos o incrementos de patrimonio.

b) El resultado de aplicar el tipo medio efectivo de gravamen a la parte de base liquidable calculada por aplicación de la pertinente normativa interna y correspondiente a las rentas gravadas en el extranjero.

2\. A estos efectos, el tipo medio efectivo de gravamen será el resultado de multiplicar por 100 el cociente obtenido de dividir la cuota líquida por la base liquidable. A tal fin se deberá diferenciar el tipo de gravamen que corresponda a las rentas que deban integrarse en la parte general de la base liquidable del período impositivo y el que corresponda a las rentas a integrarse en la parte especial del ahorro, según proceda. El tipo de gravamen se expresará con dos decimales.

3\. Cuando se obtengan rentas en el extranjero a través de un establecimiento permanente se practicará la deducción por doble imposición internacional prevista en este artículo, y en ningún caso resultará de aplicación el procedimiento de eliminación de la doble imposición previsto en el artículo 36 de la Ley Foral 26/2016, de 28 de diciembre, del Impuesto sobre Sociedades.


```catala
scope NavarreDoubleTaxationDeduction:
  # Art. 67.2: no existe tipo medio si la base liquidable general y del ahorro es cero.
  definition effective_rate equals
    if general_taxable_base + savings_taxable_base <= $0 then Absent
    else
      Present content
        ((decimal of
            (integer of
              (((decimal of net_tax_liability) * 10000.0)
                / ((decimal of general_taxable_base) + (decimal of savings_taxable_base)))))
          / 10000.0)

  # Arts. 67.1.b) y 67.2: se aplica el tipo medio a las rentas extranjeras de ambas
  # partes de la base; el producto se conserva en decimal hasta la conversión final.
  definition double_taxation_deduction equals
    match effective_rate with pattern
    -- Absent: $0.00
    -- Present content rate:
      $1.00 *
        (if decimal of (Money.max of $0.00, foreign_tax_paid)
            < rate *
              (decimal of (Money.max of $0.00, foreign_income_general)
                + decimal of (Money.max of $0.00, foreign_income_savings))
          then decimal of (Money.max of $0.00, foreign_tax_paid)
          else rate *
            (decimal of (Money.max of $0.00, foreign_income_general)
              + decimal of (Money.max of $0.00, foreign_income_savings)))

  definition effective_average_tax_rate equals effective_rate
```
