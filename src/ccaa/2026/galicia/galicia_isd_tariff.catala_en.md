> Module Galicia_isd_tariff
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W5-ISD-GA-05 — Tarifa autonómica gallega de la donación: las tres escalas del art. 9 y su orden de aplicación

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones.json`, ticket `W5-ISD-GA-05`; artículos: Galicia 9). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`fa2d7e5b6f6889209c61e5530416c3af61f77c9b3825bc2e35853bf2696291f3`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
# Art. 9 del Decreto Legislativo 1/2011 (Galicia): tarifa autonómica del impuesto sobre
# sucesiones y donaciones. En la donación solo son aplicables las letras b) (grupos I y II con
# escritura pública) y c) (grupos III y IV), con la vuelta a la tarifa de la letra a) cuando no
# se cumplan los requisitos de la letra b).
declaration scope GaliciaIsdTariff:
  input taxable_base content money
  # Art. 9: «en función de los grados de parentesco señalados en el artículo 6.dos de este texto
  # refundido». Los grupos del art. 6.dos de Galicia son los mismos cuatro del art. 20.2 de la
  # Ley 29/1987 (solo cambian las cuantías de la reducción, que aquí no se aplican), y por eso
  # se comparte una única enumeración declarada en `Isd_state_tariff_and_tax` (ADR 012).
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  # Art. 9.b): «siempre que los sujetos pasivos estén incluidos en los grupos I y II [...] y la
  # donación se formalice en escritura pública, se aplicará la siguiente tarifa», y «En el caso
  # de no se cumplieran los requisitos establecidos en esta letra, será de aplicación la tarifa
  # señalada en la letra anterior».
  input donation_formalized_in_public_deed content boolean
  internal donation_scale content list of Fiscal_math.ScaleBracket
  internal general_scale content list of Fiscal_math.ScaleBracket
  internal groups_iii_and_iv_scale content list of Fiscal_math.ScaleBracket
  # [sub-scope de la spec congelada; lo declara el Coder] scale_scope scope Fiscal_math.ProgressiveScale
  output applicable_scale content list of Fiscal_math.ScaleBracket
  output gross_tax content money
```
