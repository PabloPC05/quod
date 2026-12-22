> Module Batch_acreditaragonart12210

# F300-039

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:957-978`

###### Artículo 122-10. Bonificación en cuota aplicable a la adquisición de su vivienda habitual por parte de personas físicas incluidas en determinados colectivos.

1\. En las transmisiones de aquellos inmuebles que vayan a constituir la vivienda habitual del adquirente, este podrá aplicarse, en el concepto «Actos jurídicos documentados», una bonificación sobre la cuota tributaria íntegra, según los requisitos y porcentajes siguientes:

a) Para las personas físicas menores de 35 años, siempre que el valor real del bien inmueble no supere los 100.000 euros: una bonificación del 30 por 100 de la cuota íntegra.

b) Para las personas con discapacidad igual o superior al 65 por 100, siempre que el valor real del bien inmueble no supere los 100.000 euros: una bonificación del 30 por 100 de la cuota íntegra.

c) Para mujeres víctimas de violencia de género, considerando tales aquellas que cuenten con orden de protección en vigor o sentencia judicial firme por tal motivo en los últimos 10 años, siempre que el valor real del bien inmueble no supere los 100.000 euros: una bonificación del 30 por 100 de la cuota íntegra.

Las bonificaciones en cuota previstas en este artículo serán compatibles entre sí.

2\. A los efectos de lo dispuesto en este artículo, el concepto de vivienda habitual es el establecido en la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, en su redacción vigente a 31 de diciembre de 2012.

3\. El grado de discapacidad igual o superior al 65 por 100 será el reconocido de conformidad con el Real Decreto 1971/1999, de 23 de diciembre, de procedimiento para el reconocimiento, declaración y calificación del grado de discapacidad, o en la normativa aplicable en esta materia vigente en cada momento.

4\. En los supuestos de adquisición de *pro indiviso*, en la que no todos los propietarios cumpliesen los requisitos para poder aplicar las bonificaciones por edad, discapacidad o violencia de género, previstas en el apartado 1 de este artículo, se aplicará la deducción correspondiente en proporción a su participación en la adquisición.

    > <small>Se añade por el art. 2.11 de la Ley 10/2015, de 28 de diciembre. [Ref. BOE-A-2016-822](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-822).</small>

    > <small>Téngase en cuenta que esta adición tiene efectos desde el 1 de enero de 2016, según establece la disposición final 2.2 de la citada ley.</small>

```catala-metadata
declaration scope BatchACreditAragonArt12210:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchACreditAragonArt12210:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.30000000)) else $0
```
