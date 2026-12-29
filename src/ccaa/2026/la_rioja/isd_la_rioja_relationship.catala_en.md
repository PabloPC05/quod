> Module Isd_la_rioja_relationship

# W8-LR-01 · ISD 2026 · La Rioja · Equiparación de parejas

## `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:1117-1119`

###### Artículo 42. Grupos de parentesco.

A los efectos de lo previsto en este capítulo, se asimilan a cónyuges los miembros de parejas de hecho que hayan tenido convivencia estable de pareja durante, al menos, los dos años anteriores a la fecha de devengo del impuesto y cuya unión se encuentre inscrita en el Registro de Parejas de Hecho de La Rioja creado por el Decreto 30/2010, de 14 de mayo, o en registros análogos existentes en otras administraciones públicas dentro o fuera del ámbito español.

## Contrato de cálculo · ADR 083

El expediente acredita la inscripción riojana o análoga y la convivencia inmediatamente anterior al devengo. La equiparación opera en el capítulo III. La convivencia de los arts. 37 bis y 41 se comprueba por separado.

```catala-metadata
declaration scope IsdLaRiojaRegisteredPartner:
  input registered_partnership content boolean
  input cohabitation_years content integer
  output equivalent_spouse content boolean
```

```catala
scope IsdLaRiojaRegisteredPartner:
  assertion cohabitation_years >= 0
  definition equivalent_spouse equals registered_partnership and cohabitation_years >= 2
```
