> Module Batch_eplatformshipment

# F300-243

`sources/liva_37_1992/2026/BOE-A-1992-28740.md:613-624`

###### Artículo 8 bis. Entregas de bienes facilitadas a través de una interfaz digital.

Cuando un empresario o profesional, utilizando una interfaz digital como un mercado en línea, una plataforma, un portal u otros medios similares, facilite:

a) La venta a distancia de bienes importados de países o territorios terceros en envíos cuyo valor intrínseco no exceda de 150 euros, o

b) La entrega de bienes en el interior de la Comunidad por parte de un empresario o profesional no establecido en la Comunidad a una persona que no tenga la condición de empresario o profesional actuando como tal, se considerará en ambos supuestos que el empresario o profesional titular de la interfaz digital ha recibido y entregado por sí mismo los correspondientes bienes y que la expedición o el transporte de los bienes se encuentra vinculado a la entrega por él realizada.

A efectos de lo previsto en esta ley, la determinación del valor intrínseco de los bienes se efectuará en los términos previstos en la legislación aduanera.

    > <small>Se añade, con efectos de 1 de julio de 2021, por el art. 10.2 del Real Decreto-ley 7/2021, de 27 de abril. [Ref. BOE-A-2021-6872#ad](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-6872)</small>

```catala-metadata
declaration scope BatchEPlatformShipment:
  input measure content money
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchEPlatformShipment:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure <= $150.00)
```
