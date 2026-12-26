> Module Bizkaia_residence
> Using Fiscal_types

# W2-BI-01 — Residencia habitual en el Territorio Histórico de Bizkaia y ámbito subjetivo (arts. 2 y 3)

Texto legal aplicable copiado literalmente de `sources/ccaa/2026/bizkaia/NF-13-2013.md`; las notas de consolidación y los apartados ajenos a la interfaz congelada no se incorporan.

```catala-metadata
declaration scope BizkaiaResidence:
  # Art. 3.1: reglas aplicadas sucesivamente. Regla 1.ª: permaneciendo en el País Vasco un mayor
  # número de días del período impositivo, más días en Bizkaia que en cada uno de los otros dos
  # Territorios Históricos.
  input days_in_basque_country content integer
  input days_in_bizkaia content integer
  input days_in_alava content integer
  input days_in_gipuzkoa content integer
  # Art. 3.2: no permanecer más de 183 días en España y radicar aquí el núcleo de intereses.
  input days_in_spain content integer
  input core_of_interests_in_bizkaia content boolean
  # Art. 3.1 reglas 2.ª y 3.ª: mayor parte de la base imponible y última residencia declarada.
  input share_of_tax_base_in_bizkaia content decimal
  input share_of_tax_base_in_alava content decimal
  input share_of_tax_base_in_gipuzkoa content decimal
  input last_declared_residence_in_bizkaia content boolean
  output has_habitual_residence_in_bizkaia content boolean
  output residence_rule_applied content integer
```

## Artículos 2 y 3 — texto literal relevante

Artículo 2. Ámbito de aplicación subjetivo.

Lo dispuesto en esta Norma Foral será de aplicación a los siguientes obligados tributarios del Impuesto sobre la Renta de las Personas Físicas:

1. A título de contribuyente:

a) A las personas físicas que, conforme a lo dispuesto en el artículo siguiente, tengan su residencia habitual en Bizkaia.

## Artículo 3. Residencia habitual — texto literal relevante

1. Se entenderá que una persona física tiene su residencia habitual en el Territorio Histórico de Bizkaia aplicando sucesivamente las siguientes reglas:

1. Cuando permaneciendo en el País Vasco un mayor número de días del período impositivo, el número de días que permanezca en Bizkaia sea superior al número de días que permanezca en cada uno de los otros dos Territorios Históricos del País Vasco.

2. Cuando tenga en Bizkaia su principal centro de intereses. Se considerará que se produce tal circunstancia cuando obteniendo una persona física en el País Vasco la mayor parte de la base imponible de este Impuesto, obtenga en Bizkaia más parte de la base imponible que la obtenida en cada uno de los otros dos Territorios Históricos, excluyéndose, a ambos efectos, las rentas y ganancias patrimoniales derivadas del capital mobiliario y las bases imponibles imputadas.

3. Cuando sea Bizkaia el territorio de su última residencia declarada a efectos de este Impuesto.

La regla segunda se aplicará cuando, de conformidad con lo dispuesto en la primera no haya sido posible determinar la residencia habitual en ningún territorio, común o foral. La regla tercera se aplicará cuando se produzca la misma circunstancia, tras la aplicación de lo dispuesto en las reglas primera y segunda.

2. Las personas físicas residentes en territorio español, que no permanezcan en dicho territorio más de 183 días durante el año natural, se considerarán residentes en el País Vasco cuando en el mismo radique el núcleo principal o la base de sus actividades empresariales o profesionales o de sus intereses económicos.

Cuando de conformidad con lo previsto en el párrafo anterior, las personas físicas tengan su residencia habitual en el País Vasco, se considerará que las mismas residen en Bizkaia cuando radique en dicho territorio el núcleo principal o la base de sus actividades empresariales o profesionales o de sus intereses económicos.

## Implementación

```catala
scope BizkaiaResidence:
  # Las reglas del artículo se aplican sucesivamente. Los dos primeros bloques calculan
  # si alguno de los tres territorios queda determinado antes de evaluar la regla siguiente.
  definition residence_rule_applied equals
    let basque_days_rule_determines_a_territory equals
      (days_in_basque_country > (days_in_spain - days_in_basque_country))
      and ((days_in_bizkaia > days_in_alava and days_in_bizkaia > days_in_gipuzkoa)
        or (days_in_alava > days_in_bizkaia and days_in_alava > days_in_gipuzkoa)
        or (days_in_gipuzkoa > days_in_bizkaia and days_in_gipuzkoa > days_in_alava)) in
    let bizkaia_wins_days_rule equals
      (days_in_basque_country > (days_in_spain - days_in_basque_country))
      and (days_in_bizkaia > days_in_alava)
      and (days_in_bizkaia > days_in_gipuzkoa) in
    let basque_tax_base_rule_determines_a_territory equals
      ((share_of_tax_base_in_bizkaia + share_of_tax_base_in_alava
        + share_of_tax_base_in_gipuzkoa) > 0.5)
      and ((share_of_tax_base_in_bizkaia > share_of_tax_base_in_alava
            and share_of_tax_base_in_bizkaia > share_of_tax_base_in_gipuzkoa)
        or (share_of_tax_base_in_alava > share_of_tax_base_in_bizkaia
            and share_of_tax_base_in_alava > share_of_tax_base_in_gipuzkoa)
        or (share_of_tax_base_in_gipuzkoa > share_of_tax_base_in_bizkaia
            and share_of_tax_base_in_gipuzkoa > share_of_tax_base_in_alava)) in
    let bizkaia_wins_tax_base_rule equals
      ((share_of_tax_base_in_bizkaia + share_of_tax_base_in_alava
        + share_of_tax_base_in_gipuzkoa) > 0.5)
      and (share_of_tax_base_in_bizkaia > share_of_tax_base_in_alava)
      and (share_of_tax_base_in_bizkaia > share_of_tax_base_in_gipuzkoa) in
    if bizkaia_wins_days_rule then 1
    else if (basque_days_rule_determines_a_territory = false)
      and (days_in_spain <= 183)
      and core_of_interests_in_bizkaia then 2
    else if (basque_days_rule_determines_a_territory = false)
      and bizkaia_wins_tax_base_rule then 2
    else if (basque_days_rule_determines_a_territory = false)
      and (basque_tax_base_rule_determines_a_territory = false)
      and last_declared_residence_in_bizkaia then 3
    else 0

  definition has_habitual_residence_in_bizkaia equals
    residence_rule_applied > 0
```
