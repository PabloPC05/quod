> Module Batch_bfarmbasethreshold

# F300-095

`sources/lgss_8_2015/2026/BOE-A-2015-11724.md:5963-5986`

###### Artículo 325. Especialidades en materia de cotización.

La incorporación al Sistema Especial para Trabajadores por Cuenta Propia Agrarios previsto en el artículo anterior determinará la aplicación de las normas de cotización al Régimen Especial de los Trabajadores por Cuenta Propia o Autónomos contenidas en los artículos 308 y siguientes, con las especialidades que se indican a continuación:

a) Respecto de las contingencias de cobertura obligatoria, si el trabajador optase por una base de cotización hasta el 120 por ciento de la base mínima del tramo 1 de la tabla general a que se refiere la regla 1.ª del artículo 308.1.a), el tipo de cotización aplicable será del 18,75 por ciento.

Si, en cambio, el trabajador optase por una base de cotización igual o superior a la señalada en el párrafo anterior, sobre la cuantía que exceda de aquella se aplicará el tipo de cotización vigente en cada momento en este régimen especial para las contingencias comunes.

Los tipos de cotización indicados anteriormente resultarán de aplicación, asimismo, a las bases de cotización definitivas que resulten del procedimiento de regularización a la que se refiere la letra c) del artículo 308.1.

b) Respecto de las contingencias de cobertura voluntaria, la cuota se determinará aplicando, tanto sobre la cuantía completa de la base de cotización provisional, como sobre la definitiva, los siguientes tipos de cotización:

Para la cobertura de la incapacidad temporal y de la protección por cese de actividad, se aplicarán los tipos establecidos en las correspondientes Leyes de Presupuestos Generales del Estado.

Para la cobertura de las contingencias de accidentes de trabajo y enfermedades profesionales, se aplicarán los tipos de cotización establecidos para cada actividad económica, ocupación o situación en la tarifa de primas establecidas legalmente, sin perjuicio de lo que las Leyes de Presupuestos Generales del Estado puedan establecer, en particular, respecto de la protección por incapacidad permanente y muerte y supervivencia derivadas de dichas contingencias profesionales, conforme a lo dispuesto en los artículos 19.3 y 326.

c) Las personas trabajadoras por cuenta propia o autónomas acogidos a la protección por contingencias profesionales o por cese de actividad tendrán una reducción de 0,5 puntos porcentuales en la cotización por la cobertura de incapacidad temporal derivada de contingencias comunes.

Cuando no se haya optado por dar cobertura a la totalidad de las contingencias de accidente de trabajo y enfermedades profesionales, deberá efectuarse una cotización adicional para la financiación de las prestaciones previstas en los capítulos VIII y IX del Título II en los términos que, en su caso, puedan prever las Leyes de Presupuestos Generales del Estado.

    > <small>Se modifica, con efectos de 1 de enero de 2023, por el art. 1.13 del Real Decreto-ley 13/2022, de 26 de julio. [Ref. BOE-A-2022-12482#ap](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-12482)</small>

    > <small>Se modifica por la disposición final 2.15 del Real Decreto-ley 28/2018, de 28 de diciembre. [Ref. BOE-A-2018-17992#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-17992)</small>

```catala-metadata
declaration scope BatchBFarmBaseThreshold:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchBFarmBaseThreshold:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 1.20000000)) else $0
```
