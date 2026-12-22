> Module Fifty_publicpolicy

# F50-25

`sources/ccaa/2026/asturias/BOE-A-2015-945.md:1487-1498`

###### Artículo 39 ter. Deducción aplicable a las escrituras y actas notariales que contengan actos o contratos relacionados con el desarrollo de políticas públicas.

1\. Se aplicará una deducción del 100 por ciento de la cuota en las escrituras y actas notariales cuando se formalicen actos o contratos relacionados con el desarrollo de políticas públicas cuando el obligado al pago del impuesto sea una empresa pública del Principado de Asturias.

2\. Para que la presente deducción resulte de aplicación deberá aportarse certificado emitido por la consejería a la que esté adscrita la empresa pública acreditativo de que el hecho imponible se ha generado como consecuencia del desarrollo de una política pública.

    > <small>Se añade por el 39.13 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-3124)</small>

### CAPÍTULO V. Tributos sobre el Juego

#### Sección 1.ª Tasa fiscal sobre los juegos de suerte, envite o azar

```catala-metadata
declaration scope FiftyPublicPolicy:
  input gross_tax content money
  input notarial_deed content boolean
  input public_company content boolean
  input public_policy content boolean
  input certificate content boolean
  output relief_amount content money

```

```catala
scope FiftyPublicPolicy:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (notarial_deed and public_company and public_policy and certificate)
    then $1.00 * ((decimal of gross_tax) * 1.00000) else $0
```
