> Module Batch_acreditaragonart1227

# F300-038

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:917-934`

###### Artículo 122-7. Bonificación de la cuota tributaria en operaciones de préstamo a microempresas.

1\. Las primeras copias de escrituras públicas que documenten contratos de préstamo concedidos a microempresas autónomas, según la definición dada por la "Recomendación de la Comisión de las Comunidades Europeas de 6 de mayo de 2003, sobre la definición de microempresas, pequeñas y medianas empresas", tendrán una bonificación del 50 por 100 de la cuota tributaria del subconcepto "Documentos Notariales" previsto en el artículo 31.2 del Texto Refundido de la Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, aprobado por Real Decreto Legislativo 1/1993, de 24 de septiembre.

2\. La bonificación estará condicionada al cumplimiento de los siguientes requisitos:

a) La microempresa deberá tener la residencia fiscal en la Comunidad Autónoma de Aragón.

b) Al menos el 50 por 100 del préstamo debe destinarse a la adquisición o construcción de elementos de inmovilizado material ubicados en la Comunidad Autónoma de Aragón afectos a una actividad económica. La puesta en funcionamiento de la inversión ha de producirse antes del transcurso de dos años desde la obtención del préstamo.

c) El inmovilizado material deberá mantenerse durante el plazo mínimo de cinco años, excepto que su vida útil fuera inferior.

d) Deberá constar en la escritura pública de formalización del préstamo el destino de los fondos obtenidos.

    > <small>Se añade por el art. 2.3 de la Ley 12/2010, de 29 de diciembre. [Ref. BOE-A-2011-3639](https://www.boe.es/buscar/doc.php?id=BOE-A-2011-3639).</small>

    > <small>Redactado conforme a la corrección de errores publicada en BOA núm. 26, de 7 de febrero de 2011.</small>

```catala-metadata
declaration scope BatchACreditAragonArt1227:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchACreditAragonArt1227:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.50000000)) else $0
```
