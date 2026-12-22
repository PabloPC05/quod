###### Artículo 5 sexties. Deducción por donaciones para paliar los efectos del conflicto de Ucrania sobre las personas.

1\. Durante el ejercicio fiscal de 2022 se establece una deducción del 50% del valor de los bienes o cuantías dinerarias de las donaciones efectuadas a entidades de las previstas en la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin finalidades lucrativas y de los incentivos fiscales al mecenazgo, que se destinen a actividades y programas para paliar los efectos sobre las personas generados por la invasión de Ucrania por parte del ejército ruso, con el límite de 150 euros.

2\. La efectividad de la donación se acreditará mediante la expedición, por parte de la entidad receptora de la donación, del certificado correspondiente.




```catala-metadata
declaration scope Benefit:
  input base_amount content money
  input completed_age content integer
  input net_wealth content money
  output benefit_amount content money
```

```catala
scope Benefit:
  definition benefit_amount equals $1.00 * (Decimal.min of ((((decimal of base_amount)) * 0.5), (decimal of $150)))
```
