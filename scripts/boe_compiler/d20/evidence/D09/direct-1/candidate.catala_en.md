###### Artículo 53 bis. Deducción aplicable a las agregaciones, agrupaciones y segregaciones para posterior agregación o agrupación de fincas rústicas.

1\. A las agregaciones y agrupaciones de fincas rústicas se les aplicará una deducción del 100 % en la cuota correspondiente al gravamen gradual sobre actos jurídicos documentados, documentos notariales, que recaiga sobre dicho suelo. A estos efectos, se entenderá por fincas rústicas las definidas como tales según la normativa regulatoria del catastro inmobiliario.

En caso de que sobre la finca rústica exista una construcción que no esté afecta a una explotación agraria en funcionamiento, la deducción no se extenderá a la parte de la cuota que se corresponda con el valor en la base liquidable de dicha construcción y del suelo sobre el que se asienta.

2\. La deducción regulada en el apartado 1 de este artículo será, asimismo, aplicable, con las mismas condiciones, a las segregaciones de fincas cuando dicha segregación tenga por finalidad una agregación o agrupación de fincas de suelo rústico posterior que se vaya a realizar en los mismos términos que se establecen en el apartado 1 de este artículo. Esta condición se entenderá cumplida solamente cuando en la misma escritura pública de segregación o en una escritura pública de la misma fecha se otorgue la agregación o agrupación de fincas que incluya alguna de las fincas segregadas.

3\. En caso de incumplimiento de los requisitos exigidos en los números anteriores para la aplicación de esta deducción, la persona beneficiaria deberá ingresar el importe del beneficio disfrutado y los intereses de demora, mediante la presentación de una autoliquidación complementaria, en el plazo de un mes desde el incumplimiento de la condición.




```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:

  # Article 53 bis.1: deducció del 100 % sobre la quota gradual d'actes jurídics documentats, documents notarials, que recaigui sobre sòl rústic.
  # Projecció de la primera categoria: agregacions i agrupacions de finques rústiques.
  # base_amount es pren com la magnitud monetària sobre la qual s'aplica el benefici, abans dels límits propis.

  definition benefit_amount equals $1.00 * (decimal of base_amount * 1.00)

  # Omissió: si hi ha una construcció no afecta a una explotació agrària en funcionament, la deducció no inclou la part de quota corresponent al valor en la base liquidable de la construcció i del sòl on s'assenta; aquestes dades no són entrades.
  # Omissió: les finques rústiques són les definides com a tals segons la normativa reguladora del cadastre immobiliari; aquesta qualificació no és una entrada.
  # Omissió: l'article també estén la deducció a segregacions amb finalitat d'agregació o agrupació posterior; cal que l'acte consti en la mateixa escriptura pública o en una de la mateixa data i inclogui alguna finca segregada. No es pot determinar amb les entrades.
  # Omissió: l'incompliment dels requisits comporta reintegrament del benefici i interessos de demora mitjançant autoliquidació complementària en el termini d'un mes; no es pot determinar amb les entrades.
  # Vigència: afegit per l'article únic.9 de la Llei 5/2025, de 21 de juliol (BOE-A-2025-16834). L'article no especifica aquí una data d'entrada en vigor.
  # Remissió: «normativa regulatoria del catastro inmobiliario».
```
