> Module Batch_cdelegatedconversionlimit

# F300-139

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:5129-5146`

###### Artículo 511. Delegación de la facultad de excluir el derecho de suscripción preferente en caso de emisión de obligaciones convertibles.

1\. En el caso de sociedades cotizadas, cuando la junta general delegue en los administradores la facultad de emitir obligaciones convertibles, podrá atribuirles también la facultad de excluir el derecho de suscripción preferente en relación a las emisiones de obligaciones convertibles que sean objeto de delegación si el interés de la sociedad así lo exigiera. En tal caso, el número máximo de acciones en que puedan convertirse las obligaciones atendiendo a su relación de conversión inicial, de ser fija, o a su relación de conversión mínima, de ser variable, sumado al de las acciones emitidas por los administradores al amparo de la delegación prevista en el artículo 506, no podrá exceder del veinte por ciento del número de acciones integrantes del capital social en el momento de la autorización.

2\. En el anuncio de convocatoria de la junta general en el que figure la propuesta de delegar en los administradores la facultad de emitir obligaciones convertibles también deberá constar expresamente la propuesta de exclusión del derecho de suscripción preferente. Desde la convocatoria de junta general se pondrá a disposición de los accionistas un informe de los administradores en el que se justifique la propuesta de exclusión.

3\. El acuerdo de emisión de obligaciones convertibles adoptado con base en la delegación de la junta deberá acompañarse del correspondiente informe justificativo de los administradores. Este informe y, en su caso, el informe del experto independiente serán puestos a disposición de los accionistas y comunicado a la primera junta general que se celebre tras la adopción del acuerdo de emisión.

    > <small>Se modifica por el art. 3.12 de la Ley 5/2021, de 12 de abril. [Ref. BOE-A-2021-5773#at](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-5773)</small>

### CAPÍTULO VI. Especialidades de la junta general de accionistas

    > <small>Se modifica por el art. 2 de la Ley 25/2011, de 1 de agosto. [Ref. BOE-A-2011-13240](https://www.boe.es/buscar/doc.php?id=BOE-A-2011-13240).</small>

#### Sección 1.ª Competencias de la Junta General

    > <small>Se añade por el art. único.31 de la Ley 31/2014, de 3 de diciembre. [Ref. BOE-A-2014-12589](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12589).</small>

```catala-metadata
declaration scope BatchCDelegatedConversionLimit:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCDelegatedConversionLimit:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure <= 20.0000)
```
