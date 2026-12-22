###### Artículo 37. Deducciones autonómicas para adquisiciones mortis causa por sujetos incluidos en los grupos I y II.

1\. Si entre los bienes o derechos incluidos en el caudal relicto y computados para la determinación de la base imponible figurase alguno que hubiera sido o fuera a ser destinado durante el año posterior a la fecha de devengo del impuesto a la constitución de una fundación o ampliación de la dotación fundacional de una existente, siempre que esté domiciliada en La Rioja e inscrita en el censo de entidades y actividades en materia de mecenazgo y persiga fines incluidos en la Estrategia Regional de Mecenazgo, el contribuyente podrá aplicar una deducción del 25 % de la aportación.

La cantidad que no pueda ser deducida por insuficiencia de cuota se podrá utilizar como crédito fiscal en los términos previstos en el capítulo II de la Ley de Mecenazgo de la Comunidad Autónoma de La Rioja.

El incumplimiento de los requisitos anteriormente mencionados originará la pérdida del derecho y la obligación de presentar declaración complementaria del impuesto con ingreso del importe de deducción indebidamente aplicada más los correspondientes intereses de demora.

2\. En las adquisiciones mortis causa por sujetos pasivos incluidos en los grupos I y II del artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se aplicará una deducción del 99 % de la cuota que resulte después de aplicar las deducciones estatales y autonómicas.







```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:
  # Projecció de l'apartat 2 per a una adquisició mortis causa d'un subjecte dels grups I o II.
  # Cita: «se aplicará una deducción del 99 % de la cuota que resulte después de aplicar las deducciones estatales y autonómicas».
  # base_amount representa aquesta quota resultant; el benefici és el 99 % de la quota, no el saldo després de la deducció.
  # completed_age i net_wealth no intervenen en l'apartat 2.
  # Branca omesa: apartat 1, deducció del 25 % de l'aportació a una fundació que compleixi els requisits de domicili, inscripció, finalitat i termini. No es pot calcular amb les entrades disponibles; calen l'aportació, les dades de la fundació i la data de destinació.
  # L'apartat 1 també preveu crèdit fiscal per insuficiència de quota i pèrdua del dret, declaració complementària i interessos per incompliment.
  # Fets addicionals per a l'apartat 2: adquisició mortis causa i pertinença als grups I o II de l'article 20.2.a) de la Llei 29/1987.
  # Remissió: «artículo 20.2.a) de la Ley 29/1987». Els fets de categoria no són entrades; la projecció pressuposa un beneficiari d'aquests grups.
  # Vigència: el text indica que l'apartat 2 es modifica per l'art. únic.1 de la Llei 2/2024, de 7 de febrer. També cita la disposició final 1.4 de la Llei 3/2021 i l'art. 1.5 de la Llei 2/2020.
  definition benefit_amount equals
    $1.00 * (decimal of base_amount * 0.99)
```
