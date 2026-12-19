> Module Itsgf_gross_tax
> Using Fiscal_math

# W5-IP-23 — Devengo, base liquidable de 700.000 euros y escala del ITSGF

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/ip_itsgf.json`, ticket `W5-IP-23`; artículos: L38/2022 3.9, L38/2022 3.10, L38/2022 3.11). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ae74f54ccec317946a55863b1904906cdefe17bc048f74bd43f282e63de76378`) al implementar el bloque `catala`.

```catala-metadata
# Art. 3, apartados Nueve a Once, de la Ley 38/2022: base liquidable del Impuesto Temporal de
# Solidaridad de las Grandes Fortunas (mínimo exento de 700.000 euros), devengo el 31 de diciembre y
# escala de cuatro tramos, con un primer tramo al 0 por 100 hasta 3.000.000 de euros. El impuesto no
# es cedible, así que la escala es única y estatal.
declaration scope ItsgfAccrual:
  # Art. 3.Diez L38/2022: «El impuesto se devengará el 31 de diciembre de cada año y afectará al
  # patrimonio neto del cual sea titular el sujeto pasivo en dicha fecha».
  input tax_year content integer
  output accrual_date content date

declaration scope ItsgfLiquidableBase:
  # Art. 3.Nueve L38/2022: «La base imponible se reducirá, en concepto de mínimo exento, en 700.000
  # euros». A diferencia del art. 28.uno LIP, la cifra no la puede variar una Comunidad Autónoma.
  input taxable_base content money
  output liquidable_base content money

declaration scope ItsgfStateScale:
  # Art. 3.Once L38/2022: la tabla de cuatro tramos del precepto, sin escala autonómica porque el
  # art. 3.Dos.2 L38/2022 dice que «El impuesto no podrá ser objeto de cesión a las Comunidades
  # Autónomas».
  output scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope ItsgfGrossTax:
  # Art. 3.Once L38/2022: «La base liquidable del impuesto será gravada a los tipos de la siguiente
  # escala».
  input liquidable_base content money
  input scale_brackets content list of Fiscal_math.ScaleBracket
  output gross_tax content money
```
