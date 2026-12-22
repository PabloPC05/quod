###### Artículo 38 quater. Bonificación de la cuota tributaria para contribuyentes titulares de un comercio o negocio de hostelería con solera.

1\. Los contribuyentes personas físicas o jurídicas titulares de un comercio o negocio de hostelería con solera que adquieran un bien inmueble para afectarlo a su actividad podrán aplicar una bonificación del 95 por ciento de la cuota tributaria en la modalidad “Actos Jurídicos Documentados” derivada de dicha adquisición.

2\. Los contribuyentes personas físicas o jurídicas que adquieran un comercio o negocio de hostelería con solera, siempre que continúen con el mismo durante al menos 5 años, podrán aplicar una bonificación del 95 por ciento de la cuota tributaria en la modalidad “Actos Jurídicos Documentados” que se pueda devengar por la adquisición del negocio.

3\. Igualmente, se aplicará una bonificación del 95 por 100 en la modalidad «Actos Jurídicos Documentados» para los contratos de arrendamiento de locales de negocio por contribuyentes personas físicas o jurídicas titulares de un comercio o negocio de hostelería con solera para afectarlo a su actividad y para los contratos de arrendamiento de locales de negocio afectos a un comercio o negocio de hostelería con solera, siempre que el arrendatario continúe con el mismo durante al menos 5 años.

4\. Las actividades de comercio y hostelería incluidas en el ámbito de aplicación de la bonificación son las correspondientes a los epígrafes incluidos en las Agrupaciones o Grupos del Impuesto sobre Actividades Económicas que se detallan a continuación:

a) Actividades incluidas en la sección primera:

Agrupación 64. Comercio al por menor de productos alimenticios, bebidas y tabaco realizado en establecimientos permanentes.

Agrupación 65. Comercio al por menor de productos industriales no alimenticios realizado en establecimientos permanentes.

Grupo 661. Comercio mixto o integrado en grandes superficies.

Grupo 662. Comercio mixto o integrado al por menor.

Grupo 671. Servicios en restaurantes.

Grupo 672. Cafeterías.

Grupo 673. Cafés y bares con y sin comida.

Grupo 676. Servicios en chocolaterías, heladerías y horchaterías.

Grupo 681. Servicio de hospedaje en hoteles y moteles.

Grupo 682. Servicio de hospedaje en hoteles y pensiones.

Grupo 683. Servicio de hospedaje en fondas y casas de huéspedes.

Grupo 684. Servicio de hospedaje en hoteles-apartamento.

Grupo 691. Reparación de artículos eléctricos para el hogar, vehículos automóviles y otros bienes de consumo.

Grupo 971. Lavanderías, tintorerías y servicios similares.

Grupo 972. Salones de peluquería e institutos de belleza.

Epígrafe 973.1. Servicios fotográficos.

Grupo 975. Servicios de enmarcación.

Epígrafe 979.1. Servicios de pompas fúnebres.

b) Actividades incluidas en la sección segunda:

Grupo 871. Expendedores oficiales de loterías, apuestas deportivas y otros juegos, incluidos en la red comercial del Organismo Nacional de Loterías y Apuestas del Estado (excluidos los clasificados en el grupo 855).

5\. A los efectos de la aplicación de la bonificación, se entiende por comercio o negocio de hostelería con solera aquella actividad que, estando incluida en alguno de los epígrafes del apartado 4 de este precepto, ha sido desarrollada efectivamente en la Comunidad de Madrid durante el plazo de al menos 50 años desde su inicio hasta la realización del hecho imponible que determina la aplicación de la bonificación, independientemente de los posibles cambios de titularidad o de forma jurídica acaecidos a lo largo del desarrollo de la citada actividad.

6\. La bonificación a que se refiere este artículo será aplicable, exclusivamente, sobre la parte de la cuota que proporcionalmente corresponda a los bienes y derechos declarados por el sujeto pasivo, considerándose como tales a los que se encuentren incluidos de forma completa en una autoliquidación o declaración presentada dentro del plazo voluntario o fuera de este sin que se haya efectuado un requerimiento previo de la Administración tributaria.

7\. En el caso de incumplimiento del requisito de afectación, de acuerdo con la normativa del impuesto sobre la renta de las personas físicas, regulado en el apartado 1 o del de mantenimiento del negocio regulado en los apartados 2 y 3 el contribuyente que hubiese aplicado la bonificación vendrá obligado a presentar, en el plazo de un mes desde el incumplimiento, una autoliquidación complementaria aplicando el tipo impositivo general en la Comunidad de Madrid e incluyendo los correspondientes intereses de demora.





```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:

  # Projecció de la primera branca de l’article 38 quater.1: titular d’un comerç o negoci d’hostaleria amb solera que adquireix un immoble per afectar-lo a l’activitat. «podrán aplicar una bonificación del 95 por ciento».
  # Requereix fets no continguts en les entrades: titularitat, activitat inclosa als epígrafs de l’apartat 4, solera (activitat efectiva a la Comunitat de Madrid durant almenys 50 anys), adquisició d’immoble i afectació a l’activitat.
  # L’apartat 6 limita la bonificació a la part proporcional de quota corresponent a béns i drets declarats de forma completa en declaració/autoliquidació presentada dins termini voluntari o fora de termini sense requeriment previ. Aquesta proporció no es pot obtenir de les entrades.
  # Omissió: apartat 2, adquisició del negoci i manteniment durant almenys 5 anys; apartat 3, arrendaments i manteniment durant almenys 5 anys. Apartat 7: si s’incompleixen afectació o manteniment, autoliquidació complementària en un mes, tipus general i interessos.
  # Els apartats 4–5 defineixen activitats i solera; les entrades no permeten verificar-les. completed_age i net_wealth no intervenen en la regla reproduïda.
  # Vigència: afegit per la disposició final 1.7 de la Llei 6/2025, de 23 de desembre (BOE-A-2026-3218); el text aportat no especifica data d’entrada en vigor. Les remissions a la normativa de l’IRPF i al tipus general autonòmic no es poden resoldre amb les entrades.
  definition benefit_amount equals $1.00 * (decimal of base_amount * 0.95)
```
