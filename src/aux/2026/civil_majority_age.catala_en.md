> Module Civil_majority_age

# Umbral de mayoría de edad

## Artículo 240 del Código Civil (BOE-A-1889-4763)

La mayor edad empieza a los dieciocho años cumplidos.

Para el cómputo de los años de la mayoría de edad se incluirá completo el día del nacimiento.

## Alcance técnico

La entrada representa años ya cumplidos. El resultado solo indica si se alcanza el umbral del primer párrafo. El cómputo de fechas queda fuera del módulo.

```catala-metadata
declaration scope CivilMajorityAge:
  input completed_years content integer
  output meets_age_threshold content boolean
```

```catala
scope CivilMajorityAge:
  definition meets_age_threshold equals completed_years >= 18
```
