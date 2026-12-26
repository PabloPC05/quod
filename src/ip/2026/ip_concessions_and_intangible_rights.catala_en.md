> Module Ip_concessions_and_intangible_rights

# W5-IP-14 — Valoración y reglas de los artículos IP 21, IP 22

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md`.

###### Artículo 21. Concesiones administrativas.

Las concesiones administrativas para la explotación de servicios o bienes de dominio o titularidad pública, cualquiera que sea su duración, se valorarán con arreglo a los criterios señalados en el Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados.

###### Artículo 22. Derechos derivados de la Propiedad Intelectual e Industrial.

Los derechos derivados de la Propiedad Intelectual e Industrial, adquiridos de terceros, deberán incluirse en el patrimonio del adquirente por su valor de adquisición, sin perjuicio de lo previsto en el artículo 11 de esta Ley.

```catala-metadata
# Arts. 21 y 22 de la Ley 19/1991: concesiones administrativas para la explotación de servicios o
# bienes de dominio o titularidad pública (remisión al Impuesto sobre Transmisiones Patrimoniales y
# Actos Jurídicos Documentados) y derechos de propiedad intelectual e industrial adquiridos de
# terceros, que se computan por su valor de adquisición salvo la regla del art. 11.
declaration scope IpConcessionsValue:
  # Art. 21 LIP: «Las concesiones administrativas para la explotación de servicios o bienes de
  # dominio o titularidad pública, cualquiera que sea su duración, se valorarán con arreglo a los
  # criterios señalados en el Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos
  # Documentados».
  input concession_value_per_itp content money
  output concessions_value content money

declaration scope IpAcquiredIntangibleRightsValue:
  # Art. 22 LIP: «Los derechos derivados de la Propiedad Intelectual e Industrial, adquiridos de
  # terceros, deberán incluirse en el patrimonio del adquirente por su valor de adquisición, sin
  # perjuicio de lo previsto en el artículo 11 de esta Ley».
  input acquisition_value content money
  input rights_affected_to_business content boolean
  output acquired_intangible_rights_value content money
```

```catala
scope IpConcessionsValue:
  definition concessions_value equals concession_value_per_itp

scope IpAcquiredIntangibleRightsValue:
  # Los derechos afectos se valoran conforme al art. 11 y quedan agregados en ese scope.
  definition acquired_intangible_rights_value equals
    if rights_affected_to_business then $0.00 else acquisition_value
```
