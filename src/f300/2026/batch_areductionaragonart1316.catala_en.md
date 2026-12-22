> Module Batch_areductionaragonart1316

# F300-013

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1167-1188`

###### Artículo 131-6. Reducción por la adquisición mortis causa sobre empresa individual, negocio profesional o participaciones en entidades por causahabientes distintos del cónyuge o descendientes.

1\. Con el carácter de reducción propia de la Comunidad Autónoma de Aragón, en la adquisición *mortis causa* de cualquier derecho sobre una empresa individual, negocio profesional o participaciones en entidades por los causahabientes distintos del cónyuge y descendientes, se aplicará una reducción del 99 por 100 sobre el valor neto que, incluido en la base imponible, corresponda proporcionalmente al valor de los citados bienes.

Para la aplicación de dicha reducción, además de los requisitos establecidos en los artículos 131-3 o 131-4 de esta norma, pero referidos a los causahabientes distintos del cónyuge y descendientes, deberán concurrir los siguientes:

a) Que la empresa individual, negocio profesional o entidad desarrolle una actividad económica, sin que pueda tener como actividad principal la gestión de un patrimonio mobiliario o inmobiliario a que se refiere la letra a) del punto Dos del apartado Ocho del artículo 4 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, en ninguno de los tres años anteriores a la adquisición.

b) Que para la ordenación de la actividad económica se utilice, al menos, a un trabajador empleado con contrato laboral y a jornada completa.

c) Que se mantenga la plantilla media de trabajadores respecto al año anterior a la adquisición, en términos de personas/año regulados en la normativa laboral, durante un período de cinco años.

A estos efectos, se computará en la plantilla media a los trabajadores sujetos a la normativa laboral, cualquiera que sea su relación contractual, considerando la jornada contratada en relación con la jornada completa y, cuando aquella fuera inferior a esta, se calculará la equivalencia en horas.

    > <small>Se modifica el párrafo segundo del apartado 1 por el art. único.4 de la Ley 3/2025, de 27 de junio de 2025. [Ref. BOE-A-2025-14790](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-14790)</small>

    > <small>Se modifica por el art. 64.2 de la Ley 8/2022, de 29 de diciembre. [Ref. BOE-A-2023-1960](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-1960)</small>

    > <small>Se modifica por el art. único.4 de la Ley 10/2018, de 6 de septiembre. [Ref. BOE-A-2018-14114](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-14114)</small>

    > <small>Se añade por el art. 2.1 de la Ley 3/2012, de 8 de marzo. [Ref. BOE-A-2012-5203](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-5203).</small>

```catala-metadata
declaration scope BatchAReductionAragonArt1316:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchAReductionAragonArt1316:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.99000000)) else $0
```
