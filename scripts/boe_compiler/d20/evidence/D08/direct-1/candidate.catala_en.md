###### Artículo 49. Tipo impositivo reducido y deducción en la cuota para los documentos notariales de adquisición de vivienda para destinarla a vivienda habitual.

1\. En los supuestos previstos en el artículo anterior, se aplicará el tipo de gravamen reducido del 0,1 % en las adquisiciones de vivienda para destinarla a vivienda habitual por parte de los sujetos pasivos que, en el momento de producirse el hecho imponible, cumplan cualquiera de los siguientes requisitos:

a) Familias que tengan la consideración legal de numerosas según la normativa aplicable.

b) Sujetos pasivos que tengan la consideración legal de personas con discapacidad, con un grado igual o superior al 33 %, de acuerdo con el baremo a que se refiere el artículo 367 del Texto refundido de la Ley General de la Seguridad Social, aprobado mediante Real Decreto Legislativo 8/2015, de 30 de octubre.

En los casos de solidaridad tributaria, el tipo de gravamen reducido se aplicará, exclusivamente, a la parte proporcional de la base liquidable que se corresponda con la adquisición efectuada por el sujeto pasivo que tenga la consideración legal de persona con discapacidad.

Asimismo y con independencia de lo previsto en la legislación civil, en las adquisiciones para la sociedad de gananciales por cónyuges casados en dicho régimen, el tipo de gravamen reducido se aplicará al 50 % de la base liquidable cuando solo uno de los cónyuges tenga la consideración legal de persona con discapacidad.







```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:
  definition benefit_amount equals $1.00 * (decimal of base_amount * 0.001)

  # Article 49.1: “tipo de gravamen reducido del 0,1 %”. La proyección calcula el importe del tipo reducido sobre base_amount; no el saldo.
  # La regla depende de que se trate de una adquisición de vivienda para destinarla a vivienda habitual y de que el sujeto pasivo cumpla al menos uno de los requisitos indicados. Esos hechos no constan en las entradas.
  # Ramas omitidas: familia numerosa (artículo 49.1.a); discapacidad legal con grado igual o superior al 33 % (artículo 49.1.b); solidaridad tributaria, limitada a “la parte proporcional de la base liquidable”; sociedad de gananciales con un solo cónyuge con discapacidad, al “50 % de la base liquidable”.
  # Hechos adicionales necesarios: destino a vivienda habitual, categoría y condición legal del sujeto pasivo, grado de discapacidad cuando proceda, proporción de adquisición o régimen matrimonial y condición del otro cónyuge.
  # Vigencia: el apartado 2 está derogado “con efectos de 1 de enero de 2025”; artículo 49.1 modificado por Ley 6/2024, de 27 de diciembre.
  # Remisión: “En los supuestos previstos en el artículo anterior”; el contenido del artículo anterior no se proporciona.
  # completed_age y net_wealth no tienen incidencia expresa en el apartado 1.
```
