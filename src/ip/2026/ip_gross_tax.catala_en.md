> Module Ip_gross_tax
> Using Fiscal_math

# W5-IP-17 — Devengo y cuota íntegra: escala estatal del art. 30.2 y escala aprobada por la Comunidad Autónoma

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/ip_itsgf.json`, ticket `W5-IP-17`; artículos: IP 29, IP 30). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7785172aee86794894ae36530189f4551acae48f3a622797575b0b4f8cc86a8c`) al implementar el bloque `catala`.

```catala-metadata
# Arts. 29 y 30 de la Ley 19/1991: devengo el 31 de diciembre y cuota íntegra del Impuesto sobre el
# Patrimonio. La escala del art. 30.2 se declara como lista de tramos de Fiscal_math y se aplica con
# Fiscal_math.ProgressiveScale; la escala aprobada por la Comunidad Autónoma entra como entrada.
declaration scope IpAccrual:
  # Art. 29 LIP: «El Impuesto se devengará el 31 de diciembre de cada año y afectará al patrimonio
  # del cual sea titular el sujeto pasivo en dicha fecha».
  input tax_year content integer
  output accrual_date content date

declaration scope IpStateScale:
  # Art. 30.1 LIP: «La base liquidable del impuesto será gravada a los tipos de la escala que haya
  # sido aprobada por la Comunidad Autónoma».
  input regional_scale_approved content boolean
  input regional_scale_brackets content list of Fiscal_math.ScaleBracket
  # Art. 30.3 LIP: «En el caso de obligación real de contribuir, la tarifa aplicable será la
  # establecida en el apartado anterior», y lo mismo para los no residentes por obligación personal.
  input taxes_under_real_obligation content boolean
  output scale_brackets content list of Fiscal_math.ScaleBracket
  output regional_scale_applied content boolean

declaration scope IpGrossTax:
  # Art. 30.2 LIP: la base liquidable del impuesto, gravada a los tipos de la escala del precepto
  # cuando la Comunidad Autónoma no haya aprobado la suya.
  input liquidable_base content money
  input scale_brackets content list of Fiscal_math.ScaleBracket
  output gross_tax content money
```
