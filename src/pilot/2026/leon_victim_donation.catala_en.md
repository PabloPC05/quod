> Module Leon_victim_donation

# LeonVictimDonation

## CCAA_CASTILLA_Y_LEON (BOCL-h-2013-90254)

###### Artículo 18 bis. Reducción por las donaciones realizadas a víctimas del terrorismo.

Se aplicará una reducción del 99 por 100 en las donaciones realizadas a víctimas del terrorismo.

## Alcance técnico

Tipo de reducción de la donación para el donatario indicado. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope LeonVictimDonation:
  input donation content boolean
  input terrorism_victim_recipient content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope LeonVictimDonation:
  definition applicable equals donation and terrorism_victim_recipient
  definition applicable_rate equals if applicable then 0.99 else 0.0
```
