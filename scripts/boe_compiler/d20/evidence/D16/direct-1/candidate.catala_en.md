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

  # Projecció de la primera categoria esmentada: joves menors de trenta anys.
  # Article 14 quater.1: «se aplicará una bonificación del 100 % de la cuota tributaria».
  # El percentatge s’aplica a base_amount, entesa aquí com la quota abans dels límits propis.
  # La bonificació requereix també els requisits de les lletres a) a g), que les entrades no permeten verificar.
  # La lletra d) pot comportar pèrdua sobrevinguda del benefici: «El incumplimiento de los requisitos establecidos en la letra d)».
  # Hi ha una branca alternativa no projectada: persones amb discapacitat «igual o superior al 33 %»; manca aquesta dada.
  # Altres fets no disponibles: residència prèvia de tres anys; adquisició de com a mínim el 50 % de la plena propietat;
  # titularitat d’altres drets; caràcter habitual; valor de l’habitatge; base imposable de l’IRPF i modalitat de tributació;
  # préstec hipotecari i valor de taxació. net_wealth no és un requisit expressat en aquest article.
  # Apartat 2: autoliquidació complementària en un mes i interessos de demora si s’incompleix la lletra d);
  # remet a la tarifa de l’article 10, lletra a). Apartat 3: «no exime de la obligación de presentar la correspondiente autoliquidación».
  # L’article no fixa aquí una vigència temporal; es consignen les modificacions indicades al peu del BOE:
  # Llei 12/2023, disposició final 2.16 i 17; Llei 11/2023, article 10; Decret llei 4/2023, article 2.
  # La quantia es calcula per a la branca jove, però l’elegibilitat completa no es pot resoldre amb les entrades.

  definition benefit_amount equals
    if completed_age < 30 then
      $1.00 * (decimal of base_amount)
    else
      $1.00 * (decimal of base_amount)
```
