> Module Civil_emancipation_conditions

# Requisitos para la concesión de emancipación

## Artículo 241 del Código Civil (BOE-A-1889-4763)

Para que tenga lugar la emancipación por concesión de quienes ejerzan la patria potestad, se requiere que el menor tenga dieciséis años cumplidos y que la consienta. Esta emancipación se otorgará por escritura pública o por comparecencia ante el encargado del Registro Civil.

## Alcance técnico

Se presupone que el interesado es menor y que la concesión proviene de quienes ejercen la patria potestad. Comprobar conjuntamente edad mínima en años cumplidos, consentimiento y al menos una de las dos formas documentales. No decidir la validez jurídica, la inscripción ni los efectos frente a terceros.

```catala-metadata
declaration scope CivilEmancipationConditions:
  input completed_years content integer
  input minor_consents content boolean
  input public_deed content boolean
  input registry_appearance content boolean
  output meets_conditions content boolean
```

```catala
scope CivilEmancipationConditions:
  definition meets_conditions equals
    completed_years >= 16
    and minor_consents
    and (public_deed or registry_appearance)
```
