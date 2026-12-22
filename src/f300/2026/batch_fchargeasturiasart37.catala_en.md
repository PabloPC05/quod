> Module Batch_fchargeasturiasart37

# F300-295

`sources/ccaa/2026/asturias/BOE-A-2015-945.md:1433-1454`

###### Artículo 37. Tipo de gravamen aplicable a las escrituras y actas notariales en las que se formalice la declaración de obra nueva o la división horizontal de edificios destinados a viviendas en alquiler para vivienda habitual.

1\. Se aplicará el tipo del 0,3 por ciento en las escrituras públicas para formalizar la declaración de obra nueva o la división horizontal de edificios destinados a viviendas en alquiler para vivienda habitual.

La aplicación del tipo reducido tendrá carácter provisional y estará condicionada a que, dentro de los diez años siguientes a la finalización de la construcción, no se produzca cualquiera de las siguientes circunstancias:

a) Que alguna vivienda no estuviera arrendada durante un periodo continuado de dos años.

b) Que se realizara la transmisión de alguna de las viviendas.

c) Que alguno de los contratos de arrendamiento se celebrara por menos de seis meses.

d) Que alguno de los contratos de arrendamiento tuviera por objeto una vivienda amueblada y el arrendador se obligara a la prestación de alguno de los servicios complementarios propios de la industria hostelera, como restaurante, limpieza, lavado de ropa, etc.

e) Que alguno de los contratos de arrendamiento se celebrara a favor de parientes, hasta el tercer grado inclusive, de los promotores, si éstos fueran personas físicas, o de los socios, consejeros o administradores, si la promotora fuera persona jurídica.

2\. No se entenderá producida la circunstancia señalada en la letra b) anterior cuando se transmita la totalidad de la construcción a uno o varios adquirentes que continúen con la explotación de las viviendas del edificio en régimen de arrendamiento.

Los adquirentes se subrogarán en la posición del transmitente para la consolidación del tipo reducido y para las consecuencias derivadas de su incumplimiento.

3\. En caso de producirse cualesquiera de las circunstancias previstas en el apartado 1, deberá abonarse mediante autoliquidación complementaria la parte del impuesto que se hubiese dejado de ingresar como consecuencia de la reducción practicada, así como los intereses de demora.

```catala-metadata
declaration scope BatchFChargeAsturiasArt37:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchFChargeAsturiasArt37:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.00300000)) else $0
```
