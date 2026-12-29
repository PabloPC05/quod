> Module Isd_illes_balears_partnership

# W8-IB-03 · ISD 2026 · Illes Balears · Parejas estables

`analogous_public_register` incluye el propio registro balear. El llamador aplica
`equivalent_spouse` al grupo fiscal y consulta por separado `widow_rights`.

```catala-metadata
declaration scope BalearicIslandsIsdPartnership:
  input civil_section_applies content boolean
  input partnership_requirements content boolean
  input analogous_public_register content boolean
  input surviving_partner content boolean
  output equivalent_spouse content boolean
  output widow_rights content boolean
```

Fuente `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1995-1999`

###### Artículo 60. Tratamiento fiscal de las parejas estables.

1\. El régimen jurídico aplicable a los cónyuges en virtud de este capítulo en relación a las reducciones estatales y autonómicas, las cuantías y los coeficientes de patrimonio preexistente correspondientes a cada grupo de clasificación y las bonificaciones y deducciones autonómicas en el impuesto sobre sucesiones y donaciones, se hará extensivo a los miembros de las parejas estables reguladas en la Ley 18/2001, de 19 de diciembre, de parejas estables, siempre que los convivientes verifiquen todos los requisitos y las formalidades a que se refiere el artículo 1.2 de dicha ley, incluida la inscripción en el Registro de parejas estables de las Illes Balears o en cualquier otro registro público análogo de otras administraciones públicas de estados miembros de la Unión Europea, de estados integrantes del Espacio Económico Europeo o, en general, de otros estados.

2\. En todo caso, y de conformidad con lo dispuesto en el artículo 13 de la Ley 18/2001, el conviviente que sobreviva al miembro de la pareja premuerto tendrán los mismos derechos y las mismas obligaciones que los que la Compilación de Derecho Civil de las Illes Balears prevé para el cónyuge viudo, tanto en la sucesión testada como en la intestada.

## Cálculo

El llamador acredita la competencia autonómica antes de invocar el módulo
(ADR 084 §1). La entrada congelada `civil_section_applies` delimita la sección
3.ª (art. 56). El artículo 60 pertenece a la sección 4.ª y su aplicación es
independiente de esa entrada.

```catala
scope BalearicIslandsIsdPartnership:
  definition equivalent_spouse equals
    partnership_requirements and analogous_public_register
  definition widow_rights equals equivalent_spouse and surviving_partner
```
