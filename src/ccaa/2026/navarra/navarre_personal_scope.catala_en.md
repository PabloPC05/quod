> Module Navarre_personal_scope
> Using Fiscal_types

# Navarre_personal_scope

Ámbito de aplicación, sujetos pasivos y atribución de rentas (arts. 4, 10 y 11).

```catala-metadata
declaration scope NavarreResidenceCheck:
  # Art. 4: la ley se aplica a quien tenga su residencia habitual en Navarra (art. 9 del
  # Convenio Económico). El territorio NO es una entrada más de cada scope del fragmento:
  # solo esta regla de residencia lo recibe, y como constructor de `ForalTerritory`.
  input taxpayer_foral_territory content Fiscal_types.ForalTerritory
  output navarra_regime_applies content boolean

declaration scope NavarreTaxpayerStatus:
  # Art. 10: los nacionales españoles que acrediten su nueva residencia en un paraíso
  # fiscal siguen siendo sujetos pasivos en el período del cambio y en los cuatro
  # períodos impositivos siguientes.
  input spanish_nationality content boolean
  input new_residence_in_tax_haven content boolean
  input years_since_residence_change content integer
  output is_taxpayer content boolean

declaration scope NavarreIncomeAttribution:
  # Art. 11: las rentas de las entidades del art. 25 de la Ley Foral 13/2000 se atribuyen a
  # socios, herederos, comuneros o partícipes.
  input entity_income content money
  input participation_share content decimal
  output attributed_income content money
```

## Texto legal literal de sources/

Fuente: sources/ccaa/2026/navarra/BON-n-2008-90013.md.

###### Artículo 4. Ámbito de aplicación.

El impuesto que se regula en esta Ley Foral será de aplicación a los sujetos pasivos que, conforme a lo previsto en el artículo 9 del Convenio Económico, tengan su residencia habitual en Navarra.

Cuando no todos los sujetos pasivos integrados en una unidad familiar tuvieran su residencia habitual en territorio navarro y optasen por la tributación conjunta, el impuesto les será aplicable cuando resida en el citado territorio el miembro de dicha unidad con mayor base liquidable.

###### Artículo 10. Sujetos pasivos.

Son sujetos pasivos del impuesto las personas físicas que, de conformidad con lo establecido en el artículo 4 anterior, hayan de tributar a la Comunidad Foral.

Asimismo, tendrán el tratamiento de sujetos pasivos las personas físicas de nacionalidad española que, habiendo estado sometidas a la normativa foral navarra, acrediten su nueva residencia fiscal en un país o territorio considerado como paraíso fiscal. La regla contenida en este párrafo se aplicará en el período impositivo en que se efectúe el cambio de residencia y durante los cuatro períodos impositivos siguientes.




###### Artículo 11. Atribución de rentas.

Las rentas correspondientes a las sociedades civiles que no tengan la consideración de contribuyentes del Impuesto sobre Sociedades, así como a las herencias yacentes, comunidades de bienes y demás entidades a que se refiere el artículo 25 de la Ley Foral 13/2000, de 14 de diciembre, General Tributaria, se atribuirán, respectivamente, a los socios, herederos, comuneros o partícipes, de acuerdo con lo establecido en la subsección 1.ª de la sección 5.ª del capítulo II del título III de esta ley foral.



```catala
scope NavarreResidenceCheck:
  definition navarra_regime_applies equals
    taxpayer_foral_territory = Fiscal_types.ForalTerritory.Navarre
scope NavarreTaxpayerStatus:
  label ordinary_art_10_taxpayer_status
  definition is_taxpayer equals false
  label art_10_2_tax_haven_continuation
  exception ordinary_art_10_taxpayer_status
  definition is_taxpayer
  under condition
    spanish_nationality
    and new_residence_in_tax_haven
    and years_since_residence_change >= 0
    and years_since_residence_change <= 4
  consequence equals true
scope NavarreIncomeAttribution:
  definition attributed_income equals
    $1.00 * ((decimal of entity_income) * participation_share)
```
