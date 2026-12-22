> Module Batch_dtreasuryawardceiling

# F300-157

`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3262-3277`

###### Artículo 172. Enajenación de los bienes embargados.

1\. La enajenación de los bienes embargados se realizará mediante subasta, concurso o adjudicación directa, en los casos y condiciones que se fijen reglamentariamente.

El acuerdo de enajenación únicamente podrá impugnarse si las diligencias de embargo se han tenido por notificadas de acuerdo con lo dispuesto en el apartado 3 del artículo 112 de esta ley. En ese caso, contra el acuerdo de enajenación sólo serán admisibles los motivos de impugnación contra las diligencias de embargo a los que se refiere el apartado 3 del artículo 170 de esta ley.

2\. El procedimiento de apremio podrá concluir con la adjudicación de bienes a la Hacienda Pública cuando se trate de bienes inmuebles o de bienes muebles cuya adjudicación pueda interesar a la Hacienda Pública y no se hubieran adjudicado en el procedimiento de enajenación.

La adjudicación se acordará por el importe del débito perseguido, sin que, en ningún caso, pueda rebasar el 75 por ciento del tipo inicial fijado en el procedimiento de enajenación.

3\. La Administración tributaria no podrá proceder a la enajenación de los bienes y derechos embargados en el curso del procedimiento de apremio hasta que el acto de liquidación de la deuda tributaria ejecutada sea firme, salvo en los supuestos de fuerza mayor, bienes perecederos, bienes en los que exista un riesgo de pérdida inminente de valor o cuando el obligado tributario solicite de forma expresa su enajenación.

4\. En cualquier momento anterior a la adjudicación de bienes, la Administración tributaria liberará los bienes embargados si el obligado extingue la deuda tributaria y las costas del procedimiento de apremio.

##### Subsección 3.ª Terminación del procedimiento de apremio

```catala-metadata
declaration scope BatchDTreasuryAwardCeiling:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchDTreasuryAwardCeiling:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.75000000)) else $0
```
