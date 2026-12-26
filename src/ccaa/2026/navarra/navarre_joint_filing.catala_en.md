> Module Navarre_joint_filing

# W2-NA-44 — Elementos, compensación y reglas especiales de la tributación conjunta

Texto literal copiado sin modificar de `sources/ccaa/2026/navarra/BON-n-2008-90013.md`.

###### Artículo 73. Elementos de la tributación conjunta.

1\. En la tributación conjunta los rendimientos, incrementos y disminuciones de patrimonio y las atribuciones e imputaciones de renta se computarán separadamente para cada sujeto pasivo de la unidad familiar.

A estos efectos, serán aplicables las reglas generales del impuesto sobre determinación e individualización de la renta de los sujetos pasivos, de las bases imponible y liquidable y de la deuda tributaria, con las especialidades que se establecen en este Título.

2\. Las bases liquidables negativas y el saldo negativo que pudiera resultar del artículo 53.b), así como los saldos negativos de las letras a) y b) del artículo 54.2 de uno o varios miembros de la unidad familiar se compensarán con las rentas positivas de otros miembros, aplicando las reglas de compensación establecidas en los Capítulos III y IV del Título III. Las compensaciones sujetas al límite del 25 por 100 a que se refieren los artículos 53 y 54, sólo serán posibles entre miembros de la unidad familiar en la medida en que cada uno de ellos no hubiera agotado dicho límite. La compensación se efectuará por orden de cuantía, de mayor a menor, de cada porción de renta.

3\. Después de practicadas las compensaciones a que se refiere el apartado anterior, la tarifa del impuesto establecida en el artículo 59 y el tipo de gravamen previsto en el artículo 60 se aplicarán separadamente a la base liquidable general y especial del ahorro de cada sujeto pasivo de la unidad familiar, para obtener la cuota individual de cada uno de ellos.

La suma de dichas cuotas individuales determinará la cuota íntegra de la unidad familiar.

4\. Calculada la cuota íntegra de la unidad familiar, se efectuarán en esta última las deducciones establecidas en los artículos 62 y 66 que correspondan en la tributación individual de cada sujeto pasivo, a efectos de determinar respectivamente la cuota líquida y la cuota diferencial de la unidad familiar. No obstante, la deducción por mínimo personal a que se refiere el artículo 62.9.a) que corresponda a cada hijo no podrá exceder de su cuota íntegra individual.

5\. Las personas físicas integradas en una unidad familiar que hayan optado por la forma de tributación regulada en este título quedarán conjunta y solidariamente sometidas al impuesto como sujetos pasivos, sin perjuicio del derecho a prorratear entre sí la deuda tributaria, según la parte de renta sujeta que corresponda a cada uno de ellos.

No obstante lo anterior, las víctimas de violencia de género reconocidas por sentencia judicial podrán solicitar que su responsabilidad respecto a la tributación conjunta con el culpable sólo alcance a la deuda que se encuentre pendiente de pago en la fecha de la solicitud, que corresponda a su renta sujeta individual. A estos efectos, la responsabilidad correspondiente a la víctima vendrá determinada por la proporción que represente su base imponible positiva respecto de la suma de todas las bases imponibles positivas de la unidad familiar, proporción que se aplicará sobre el total de deuda pendiente en la fecha de la solicitud.

Lo dispuesto en el párrafo anterior solo será de aplicación a solicitud del contribuyente en la que se aportará la sentencia judicial, y únicamente comprenderá las deudas pendientes de pago en la fecha de la solicitud que correspondan a los cuatro periodos impositivos anteriores al de la fecha de la interposición de la primera denuncia que fundamente la sentencia.



###### Artículo 74. Compensación de partidas negativas.

1\. En la tributación conjunta serán compensables con arreglo a las normas establecidas en el artículo anterior las bases liquidables negativas, el saldo negativo que pudiera resultar de la letra b) del artículo 53 y los saldos negativos de las letras a) y b) del artículo 54.2 no compensados por los sujetos pasivos componentes de la unidad familiar en periodos impositivos anteriores en que hayan tributado individualmente.

2\. Los mismos conceptos determinados separadamente para cada uno de los sujetos pasivos en la tributación conjunta serán compensables exclusivamente, en caso de tributación individual posterior, por aquellos a quienes correspondan de acuerdo con las reglas sobre individualización de rentas contenidas en esta Ley Foral.


###### Artículo 75. Reglas especiales de la tributación conjunta.

En los supuestos de tributación conjunta se aplicarán las siguientes reglas especiales:

1.ª El límite de rentas a que se refiere el artículo 62.2 será de 60.000 euros para el conjunto de la unidad familiar.

2.ª El límite establecido en el artículo 64.1 se aplicará a la suma de las bases liquidables de todos los miembros de la unidad familiar.

3.ª El límite establecido el artículo 64.2 se aplicará a la suma de las cuotas de todos los miembros de la unidad familiar.

4.ª En los supuestos de las unidades familiares a que se refiere el artículo 71.1.c), la deducción por mínimo personal, correspondiente al padre o a la madre, establecida en el artículo 62.9.a), se incrementará en 668 euros. Dicho incremento no se producirá cuando el padre y la madre convivan, ni en los casos de custodia compartida.

```catala-metadata
declaration scope NavarreJointFiling:
  # Art. 73.1 y 73.3: cada miembro computa sus rentas por separado y la cuota íntegra de la
  # unidad es la suma de las cuotas individuales.
  input member_general_taxable_base content list of money
  input member_savings_taxable_base content list of money
  # Art. 73.2 y 74: compensación de bases y saldos negativos de los miembros.
  input member_negative_balances content list of money
  # Art. 73.4: la deducción por mínimo personal que corresponda a cada hijo no puede exceder de su
  # cuota íntegra individual.
  input member_gross_tax content list of money
  # Art. 75 regla 1.ª: el límite de rentas del art. 62.2 es de 60.000 euros para el conjunto.
  input family_unit_income content money
  # Art. 75 regla 4.ª: 668 euros de incremento del mínimo personal en las unidades del art. 71.1.c).
  input single_parent_family_unit content boolean
  input both_parents_cohabit content boolean
  input shared_custody content boolean
  internal member_quota_sum content decimal
  output family_unit_gross_tax content money
  output article_75_minimum_personal_increment content money
  output article_62_2_income_limit content money
```

```catala
scope NavarreJointFiling:
  # ADR 075: member_gross_tax debe contener las cuotas individuales posteriores a las
  # compensaciones de los arts. 73.2 y 74. La fase de cálculo individual aplica también el
  # límite de la deducción por hijo del art. 73.4 antes de agregar resultados familiares.
  definition member_quota_sum equals decimal of (Money.sum of member_gross_tax)
  definition family_unit_gross_tax equals $1.00 * member_quota_sum
  definition article_75_minimum_personal_increment equals
    if single_parent_family_unit and not both_parents_cohabit and not shared_custody then $668.00 else $0.00
  definition article_62_2_income_limit equals $60,000.00
```
