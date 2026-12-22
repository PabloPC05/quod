> Module Raw_fine

# R20-16

###### Artículo setenta y ocho

Las multas de hasta 150.253,03 euros serán impuestas por los Organismos competentes para la ejecución de esta Ley. Las de cuantía superior a 150.253,03 euros serán impuestas por el Consejo de Ministros o los Consejos de Gobierno de las Comunidades Autónomas.

    > <small>Se convierten a euros las cuantías por el anexo I de la Resolución de 20 de noviembre de 2001. [Ref. BOE-A-2001-22447](https://www.boe.es/buscar/doc.php?id=BOE-A-2001-22447).</small>

    > <small>Redactada conforme a la corrección de errores y erratas publicada en BOE núm. 2, de 2 de enero de 2002. [Ref. BOE-A-2002-36](https://www.boe.es/buscar/doc.php?id=BOE-A-2002-36).</small>

```catala-metadata
declaration scope RawFine:
  input fine_amount content money
  output executive_body content boolean
  output council content boolean

```

```catala
scope RawFine:
  input fine_amount content money
  output executive_body content boolean
  output council content boolean

  definition executive_body equals fine_amount <= 150253.03 EUR
  definition council equals fine_amount > 150253.03 EUR

# La remisión al anexo I de la Resolución de 20 de noviembre de 2001 no está disponible para su formalización.
```
