> Module Madrid_property_general_rate

# Tipo general de inmuebles

## CCAA_MADRID (BOCM-m-2010-90068)

###### Artículo 28. Tipo de gravamen aplicable a inmuebles.

Con carácter general, en la transmisión de inmuebles, así como en la constitución y en la cesión de derechos reales que recaigan sobre los mismos, excepto en los derechos reales de garantía, se aplicará el tipo del 6 por 100.

## Alcance técnico

Operaciones inmobiliarias clasificadas externamente. La transmisión, constitución y cesión son alternativas excluyentes. security_right identifica derechos de garantía. special_regime indica prioridad de un régimen especial ajeno al módulo. Devolver aplicabilidad de la regla general y el tipo en tanto por uno como optional of decimal (Present content con decimal o Absent si no aplica). No calcular cuota.

```catala-metadata
declaration scope MadridPropertyGeneralRate:
  input property_transfer content boolean
  input right_creation content boolean
  input right_assignment content boolean
  input security_right content boolean
  input special_regime content boolean
  output applicable content boolean
  output rate content optional of decimal
```

```catala
scope MadridPropertyGeneralRate:
  assertion not (property_transfer and (right_creation or right_assignment))
  assertion not (right_creation and right_assignment)
  assertion not security_right or (right_creation or right_assignment)
  definition applicable equals
    (property_transfer or right_creation or right_assignment)
    and not security_right
    and not special_regime

  definition rate equals
    if applicable then Present content 0.06 else Absent
```
