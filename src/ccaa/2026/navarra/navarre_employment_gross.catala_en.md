> Module Navarre_employment_gross

# Navarre_employment_gross

Rendimientos íntegros del trabajo (arts. 13 y 14).

```catala-metadata
declaration scope NavarreEmploymentGrossIncome:
  # Art. 14.1: contraprestaciones o utilidades, dinerarias o en especie.
  input salary_and_complements content money
  input in_kind_income content money
  # Art. 14.2: prestaciones públicas, cargos públicos, administradores, becas con relación
  # laboral y anualidades por alimentos recibidas.
  input public_pension_received content money
  input director_fees content money
  input scholarship_under_labour_relation content money
  input alimony_annuity_received content money
  internal gross_amount content decimal
  output employment_income_gross content money
```

## Texto legal literal de sources/

Fuente: sources/ccaa/2026/navarra/BON-n-2008-90013.md.

###### Artículo 13. Rendimientos íntegros del trabajo.

Se considerarán rendimientos íntegros del trabajo todas las contraprestaciones o utilidades, cualquiera que sea su denominación o naturaleza, dinerarias o en especie, que deriven, directa o indirectamente, del trabajo personal o de la relación laboral o estatutaria del sujeto pasivo y no tengan el carácter de rendimientos de actividades empresariales o profesionales.

###### Artículo 14. Contraprestaciones o utilidades.

1\. Se incluirán, en particular, entre los rendimientos del trabajo:

a) Los sueldos y sus complementos, los jornales y salarios, las gratificaciones, incentivos, pluses y pagas extraordinarias, participaciones en beneficios, ventas o ingresos y las ayudas o subsidios familiares.

b) Las retribuciones derivadas de relaciones laborales de carácter especial.

c) Las remuneraciones en concepto de gastos de representación.

d) Las dietas y asignaciones para gastos de viaje, excepto los de locomoción y los normales de manutención y estancia en establecimientos de hostelería con los límites y condiciones que reglamentariamente se establezcan.

e) Las contribuciones o aportaciones satisfechas por los promotores de planes de pensiones previstos en el Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por el Real Decreto Legislativo 1/2002, de 29 de noviembre, o por las empresas promotoras previstas en la Directiva (UE) 2016/2341 del Parlamento Europeo y del Consejo, de 14 de diciembre de 2016, relativa a las actividades y la supervisión de fondos de pensiones de empleo.

f) Las contribuciones o aportaciones satisfechas por los empresarios para hacer frente a los compromisos por pensiones asumidos por las empresas, en los términos previstos en la disposición adicional primera del texto refundido de la Ley de Regulación de los Planes y Fondos de Pensiones y en su normativa de desarrollo, incluidos los planes de previsión social empresarial.

g) Las prestaciones por desempleo.

2\. En todo caso, tendrán la consideración de rendimientos del trabajo:

a) Las siguientes prestaciones:

1.ª Las pensiones y haberes pasivos percibidos de los regímenes públicos de la Seguridad Social y Clases Pasivas y demás prestaciones públicas por situaciones de incapacidad, jubilación, accidente, enfermedad, viudedad, orfandad o similares, sin perjuicio de lo dispuesto en el artículo 7 de esta Ley Foral.

No obstante lo dispuesto en el párrafo anterior, las prestaciones por incapacidad temporal, nacimiento y cuidado de menor percibidas por quienes ejerzan actividades empresariales o profesionales se computarán como rendimiento de ellas.

2.ª Las prestaciones percibidas por los beneficiarios de mutualidades generales obligatorias de funcionarios, colegios de huérfanos y otras instituciones similares.

3.ª Las prestaciones percibidas por los beneficiarios de planes de pensiones y las percibidas de los planes de pensiones regulados en la Directiva (UE) 2016/2341 del Parlamento Europeo y del Consejo, de 14 de diciembre de 2016, relativa a las actividades y la supervisión de fondos de pensiones de empleo.

Asimismo, las cantidades percibidas en los supuestos contemplados en el artículo 8.8 del Texto Refundido de la Ley de Regulación de los Planes y Fondos de Pensiones, aprobado por el Real Decreto Legislativo 1/2002, de 29 de noviembre, tendrán el mismo tratamiento fiscal que las prestaciones de los planes de pensiones.

4.ª Las prestaciones percibidas por los beneficiarios de contratos de seguros concertados con mutualidades de previsión social cuyas aportaciones hayan podido ser, al menos en parte, gasto deducible para la determinación del rendimiento neto de las actividades empresariales o profesionales u objeto de reducción en la base imponible del Impuesto. Dichas prestaciones se integrarán en la base imponible en la medida en que la cuantía percibida exceda de las aportaciones que no hayan podido ser objeto de reducción o minoración en la base imponible del Impuesto por incumplir los requisitos subjetivos previstos en el artículo 55.1, punto 2.º, letra a) de esta Ley Foral.

5.ª Las prestaciones percibidas por los beneficiarios de contratos de seguro colectivo que instrumenten los compromisos por pensiones asumidos por las empresas, en los términos previstos en la disposición adicional primera del texto refundido de la Ley de Regulación de los Planes y Fondos de Pensiones y en su normativa de desarrollo, incluidos los planes de previsión social empresarial.

A efectos de esta Ley Foral tendrán la consideración de planes de previsión social empresarial los regulados en la normativa estatal.

6.ª Las prestaciones percibidas por los beneficiarios de los planes de previsión asegurados.

A efectos de esta Ley Foral tendrán la consideración de planes de previsión asegurados los regulados en la normativa estatal.

7.ª Las prestaciones percibidas por los beneficiarios de los seguros de dependencia conforme a lo dispuesto en la normativa estatal.

b) Las cantidades que se abonen, por razón de su cargo a los miembros del Parlamento de Navarra, del Parlamento Europeo, de las Cortes Generales, de las Asambleas Legislativas Autonómicas y de las Corporaciones Locales.

c) Las retribuciones de los administradores y miembros de los Consejos de Administración, de las Juntas que hagan sus veces y demás miembros de otros órganos representativos.

d) Las pensiones compensatorias recibidas del cónyuge o pareja estable y las anualidades por alimentos.

e) Los derechos especiales de contenido económico que se reserven los fundadores o promotores de una sociedad como remuneración de servicios personales.

f) Las becas, cuando se deriven de una relación de las descritas en el artículo 13.

g) Las retribuciones percibidas por quienes colaboren en actividades humanitarias o de asistencia social promovidas por entidades sin ánimo de lucro.

h) Los rendimientos derivados de la elaboración de obras literarias, artísticas o científicas, siempre que se ceda el derecho a su explotación. No obstante, estos rendimientos se calificarán como rendimientos de actividades empresariales o profesionales cuando supongan la ordenación por cuenta propia de medios de producción y de recursos humanos o de uno de ambos, con la finalidad de intervenir en la producción o distribución de bienes o servicios.






```catala
scope NavarreEmploymentGrossIncome:
  definition gross_amount equals
    (decimal of salary_and_complements)
    + (decimal of in_kind_income)
    + (decimal of public_pension_received)
    + (decimal of director_fees)
    + (decimal of scholarship_under_labour_relation)
    + (decimal of alimony_annuity_received)
  definition employment_income_gross equals $1.00 * gross_amount
```
