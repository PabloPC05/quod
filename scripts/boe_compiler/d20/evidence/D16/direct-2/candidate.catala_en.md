###### Artículo 14 quater. Bonificación autonómica para la adquisición de la primera vivienda habitual por jóvenes menores de treinta años y personas con discapacidad.

1\. En las transmisiones onerosas de inmuebles que vayan a constituir la primera vivienda habitual de jóvenes menores de treinta años, o de personas con un grado de discapacidad igual o superior al 33 %, se aplicará una bonificación del 100 % de la cuota tributaria, siempre que concurran los siguientes requisitos:

a) El adquiriente debe tener su residencia habitual en las Illes Balears durante al menos los tres años inmediatamente anteriores a la fecha de la adquisición.

b) La vivienda debe ser la primera vivienda respecto de la que adquiera, en un porcentaje igual o superior al 50 %, la plena propiedad.

c) El adquirente no puede ser titular o cotitular en un porcentaje igual o superior al 50 % de ningún otro derecho de propiedad plena o de uso o disfrute respecto de ninguna otra vivienda.

d) La vivienda adquirida tendrá que alcanzar el carácter de habitual de acuerdo con la definición y los requisitos establecidos en cada momento por la normativa reguladora del impuesto sobre la renta de las personas físicas.

e) El valor real o declarado –si este es superior– de la vivienda no podrá ser superior a 270.151,20 euros.

f) La base imponible total por el impuesto sobre la renta de las personas físicas del contribuyente correspondiente al último período impositivo cuyo plazo de declaración haya finalizado, no podrá ser superior a 52.800 euros en el caso de tributación individual o a 84.480 euros en el caso de tributación conjunta.

g) El adquiriente debe haber contratado con una entidad financiera un préstamo con garantía hipotecaria por un importe igual o superior al 60 % del valor de tasación de la vivienda.

2\. El incumplimiento de los requisitos establecidos en la letra d) del apartado anterior implica la pérdida sobrevenida del beneficio fiscal, y el contribuyente deberá presentar una autoliquidación complementaria en el período de un mes a contar desde la fecha en que se produzca el incumplimiento e ingresar, junto con la cuota que resulte de aplicar la tarifa a que se refiere la letra a) del artículo 10 de esta ley, los correspondientes intereses de demora.

3\. Esta bonificación no exime de la obligación de presentar la correspondiente autoliquidación del impuesto.







```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:

  # Projecció de la primera categoria en l’ordre de lectura: joves menors de trenta anys.
  # Article 14 quater.1: «se aplicará una bonificación del 100 % de la cuota tributaria».
  # Per a aquesta categoria, la quantia és el 100 % de base_amount, la quota anterior a la bonificació.
  # Si completed_age no és inferior a 30, no es compleix la condició d’edat d’aquesta categoria.
  # Branca omesa: persones «con un grado de discapacidad igual o superior al 33 %»; no hi ha entrada per comprovar-ho.
  # Falten fets per verificar els requisits de les lletres a) a g): residència habitual durant tres anys;
  # adquisició del 50 % o més de la plena propietat; titularitat d’altres drets sobre altres habitatges;
  # caràcter habitual; valor de l’habitatge; base imposable de l’IRPF i modalitat individual o conjunta;
  # préstec hipotecari i valor de taxació. net_wealth no és un criteri de l’article.
  # Article 14 quater.2: si s’incompleix la lletra d), «pérdida sobrevenida del beneficio fiscal»,
  # autoliquidació complementària en un mes i interessos de demora amb la tarifa de l’article 10.a).
  # Article 14 quater.3: «no exime de la obligación de presentar la correspondiente autoliquidación».
  # Modificacions indicades al peu del BOE: disposició final 2.16 i 17 de la Llei 12/2023;
  # article 10 de la Llei 11/2023; article 2 del Decret llei 4/2023.
  # La quantia de la projecció juvenil es calcula, però els requisits addicionals no es poden resoldre
  # amb les entrades; tampoc no es pot resoldre l’elegibilitat per discapacitat ni la seva quantia.

  definition benefit_amount equals
    if completed_age < 30 then
      $1.00 * (decimal of base_amount)
    else
      $1.00 * (decimal of 0)
```
