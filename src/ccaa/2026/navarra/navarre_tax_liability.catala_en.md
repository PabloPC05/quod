> Module Navarre_tax_liability

# Ley Foral del IRPF de Navarra, Cuota líquida y cuota diferencial (arts. 61 y 66)

Módulo de la cadena foral de Navarra para el ticket `W2-NA-38`. Los importes de entrada que corresponden a módulos de otros tickets se reciben como `input` conforme a la interfaz congelada.

## El `scope` del ticket

La `catala-metadata` está congelada en `docs/wave2_backlog/navarra.json`, ticket `W2-NA-38`, con SHA-256 `5ccbbbff5215bd1ff681177d28c0b9d406a5bc7eaf3d204339a24a862390bce0`. Se reproduce completa, sin cambios.

```catala-metadata
declaration scope NavarreTaxLiability:
  # Art. 61: cuota líquida = cuota íntegra menos las deducciones del art. 62, sin que pueda
  # resultar negativa.
  input gross_tax content money
  input total_deductions content money
  # Art. 66: la cuota diferencial minora la cuota líquida en las deducciones y los pagos a cuenta.
  input double_taxation_deduction content money
  input withholdings_and_payments_on_account content money
  input installment_payments content money
  input transparency_and_image_rights_deductions content money
  input nonresident_tax_paid_on_residence_change content money
  internal net_amount content decimal
  internal differential_amount content decimal
  output net_tax_liability content money
  output differential_tax_due content money
```

## Texto legal literal

Fuente fijada: `sources/ccaa/2026/navarra/BON-n-2008-90013.md`.

###### Artículo 61. Cuota líquida.

La cuota líquida del impuesto se obtendrá practicando en la íntegra las deducciones que procedan de las previstas en el artículo siguiente, sin que en ningún caso pueda resultar negativa.

###### Artículo 66. Cuota diferencial.

La cuota diferencial será el resultado de minorar la cuota líquida del Impuesto en los siguientes importes:

a) La deducción por doble imposición internacional prevista en el artículo siguiente.

b) Las retenciones, los ingresos a cuenta y los pagos fraccionados previstos en esta Ley Foral y en sus normas reglamentarias de desarrollo.

c) Las deducciones a que se refieren los artículos 51.8 y 52 bis.4.

d) Cuando el sujeto pasivo adquiera su condición por cambio de residencia, las retenciones e ingresos a cuenta a que se refiere el artículo 80.8, así como las cuotas satisfechas del Impuesto sobre la Renta de no Residentes y devengadas durante el periodo impositivo en que se produzca el cambio de residencia.

e) **(Derogada).**

f) **(Derogada).**





```catala
scope NavarreTaxLiability:
  # Art. 61: cuota líquida = cuota íntegra menos las deducciones del art. 62,
  # sin que pueda resultar negativa.
  definition net_amount equals
    (decimal of gross_tax) - (decimal of (Money.max of $0.00, total_deductions))

  label non_negative_net_tax_liability_art_61
  definition net_tax_liability equals $1.00 * net_amount

  label net_tax_liability_floor_art_61
  exception non_negative_net_tax_liability_art_61
  definition net_tax_liability
  under condition net_amount < 0.00
  consequence equals $0.00

  # Art. 66: todas las minoraciones de la cuota diferencial se acumulan en decimal
  # y se redondean una sola vez al publicar el resultado.
  definition differential_amount equals
      (decimal of net_tax_liability)
      - (decimal of (Money.max of $0.00, double_taxation_deduction))
      - (decimal of withholdings_and_payments_on_account)
      - (decimal of installment_payments)
      - (decimal of (Money.max of $0.00, transparency_and_image_rights_deductions))
      - (decimal of nonresident_tax_paid_on_residence_change)

  definition differential_tax_due equals $1.00 * differential_amount
```
