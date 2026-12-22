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
  # Article 37.2: deducció del 99 % de la quota resultant després d'aplicar les deduccions estatals i autonòmiques.
  # Es projecta aquesta regla general per a un beneficiari dels grups I o II; el text remet a l'article 20.2.a) de la Llei 29/1987.
  # completed_age i net_wealth no determinen la quantia en aquesta regla.
  # Branca omesa: article 37.1 preveu una deducció del 25 % de l'aportació a determinades fundacions, amb requisits de domicili, inscripció, finalitat i termini.
  # També preveu crèdit fiscal si hi ha insuficiència de quota i pèrdua del dret, declaració complementària i interessos si s'incompleixen requisits.
  # La quantia d'aquesta branca no es pot calcular amb les entrades disponibles; cal conèixer l'aportació i els fets addicionals indicats.
  # Vigència: l'apartat 2 es modifica per la Llei 2/2024, de 7 de febrer; altres modificacions citades: Llei 3/2021 i Llei 2/2020.
  # La base s'interpreta com la quota després de deduccions estatals i autonòmiques; no es calcula aquesta quota prèvia.
  definition benefit_amount equals
    $1.00 * (decimal of base_amount * 0.99)
```
