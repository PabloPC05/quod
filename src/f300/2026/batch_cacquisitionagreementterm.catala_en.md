> Module Batch_cacquisitionagreementterm

# F300-148

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:6145-6160`

###### Artículo 535 bis. Sociedad cotizada con propósito para la adquisición.

1\. Se entenderá por sociedad cotizada con propósito para la adquisición aquella que se constituya con el objeto de adquirir la totalidad o una participación en el capital de otra sociedad o sociedades cotizadas o no cotizadas, ya sea directa o indirectamente, a título de compraventa, fusión, escisión, aportación no dineraria, cesión global de activos y pasivos u otras operaciones análogas y cuyas únicas actividades hasta ese momento sean la oferta pública de valores inicial, la solicitud a admisión a negociación y las conducentes a la adquisición que, en su caso, sea aprobada por la Junta General de accionistas.

2\. Los fondos obtenidos en la oferta pública de valores se inmovilizarán en una cuenta abierta en una entidad de crédito a nombre de la sociedad cotizada con propósito para la adquisición.

3\. Las sociedades cotizadas con propósito para la adquisición deberán incluir en la denominación social la indicación «Sociedad cotizada con Propósito para la Adquisición», o su abreviatura, «SPAC, S.A.», hasta que se formalice la adquisición que sea aprobada.

4\. Los estatutos sociales de la sociedad cotizada con propósito para la adquisición deberán contemplar un plazo de 36 meses como máximo para la formalización del acuerdo de adquisición. Este plazo podrá ser ampliado, hasta un máximo de 18 meses adicionales, mediante decisión de la Junta General de Accionistas con los mismos requisitos exigibles a una modificación estatutaria.

5\. Las especialidades previstas en este Capítulo se aplicarán también a las sociedades cotizadas con propósito para la adquisición que tengan valores admitidos a negociación en sistemas multilaterales de negociación.

6\. Dejarán de aplicarse las especialidades del presente capítulo una vez formalizada la adquisición o inscrita la fusión.

    > <small>Se añade por la disposición final 6.3 de la Ley 6/2023, de 17 de marzo. [Ref. BOE-A-2023-7053#df-6](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-7053)</small>

```catala-metadata
declaration scope BatchCAcquisitionAgreementTerm:
  input measure content integer
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCAcquisitionAgreementTerm:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure <= 36)
```
