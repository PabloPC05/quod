> Module Isd_madrid_tariff_and_coefficient
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W5-ISD-MD-04 — Tarifa madrileña de dieciséis tramos y coeficiente multiplicador con tramos de patrimonio preexistente propios

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones_madrid.json`, ticket `W5-ISD-MD-04`; artículos: Madrid 23, Madrid 24). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`13b8c1f9ed11f156c63cb0bd98825885ae69f6f487d02cc414d9333df79ffe48`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
# Arts. 23 y 24 del Decreto Legislativo 1/2010 (Madrid): tarifa del impuesto y coeficiente
# multiplicador del patrimonio preexistente. Madrid ejerce la competencia del art. 21.1 de la
# Ley 29/1987 con una escala propia de dieciséis tramos —la histórica del impuesto, del 7,65 al
# 34 por cien— y la del art. 22.1 con una tabla de coeficientes cuyos tramos de patrimonio
# preexistente están expresados en euros redondos (403.000, 2.008.000 y 4.021.000) y difieren de
# los del art. 22.2 estatal (402.678,11, 2.007.380,43 y 4.020.770,98).
declaration scope IsdMadridTariff:
  # Art. 23: «La tarifa prevista en el artículo 21.1 de la Ley 29/1987 [...] será la siguiente».
  # La base liquidable llega del cierre de las reducciones del art. 20 de la Ley 29/1987.
  input taxable_base content money
  # [sub-scope de la spec congelada; lo declara el Coder] scale_scope scope Fiscal_math.ProgressiveScale
  output applicable_scale content list of Fiscal_math.ScaleBracket
  output gross_tax content money

declaration scope IsdMadridMultiplierCoefficient:
  # Art. 24.1: «La cuota tributaria prevista en el artículo 22.1 de la Ley 29/1987 [...] se
  # obtendrá aplicando a la cuota íntegra el coeficiente multiplicador en función de la cuantía del
  # patrimonio preexistente y de los grupos de parentesco siguientes».
  input gross_tax content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  internal applicable_coefficient content decimal
  internal lower_coefficient content decimal
  # Art. 24.2: «el importe máximo del tramo del patrimonio preexistente que motivaría la
  # aplicación del citado coeficiente multiplicador inferior»; en el primer tramo no hay
  # coeficiente inferior y no hay máximo que comparar.
  internal lower_band_maximum content optional of money
  internal tax_with_lower_coefficient content money
  output multiplier_coefficient content decimal
  output tax_with_multiplier content money
  # Art. 24.2: «Cuando la diferencia entre la cuota tributaria obtenida por aplicación del
  # coeficiente multiplicador que corresponda y la que resultaría de aplicar a la misma cuota
  # íntegra el coeficiente multiplicador inmediato inferior sea mayor que la que exista entre el
  # importe del patrimonio preexistente tenido en cuenta para la liquidación y el importe máximo
  # del tramo [...] aquella se reducirá en el importe del exceso».
  output excess_reduction content money
  output tax_liability content money
```
