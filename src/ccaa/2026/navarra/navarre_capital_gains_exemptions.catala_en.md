> Module Navarre_capital_gains_exemptions

# W2-NA-20 — Incrementos no justificados y exención por reinversión (arts. 44 y 45)

## Texto legal literal

### Artículo 44 — texto literal

```text
###### Artículo 44. Incrementos no justificados.

Tendrán la consideración de incrementos de patrimonio no justificados los bienes o derechos cuya tenencia, declaración o adquisición no se corresponda con la renta o patrimonio declarados por el contribuyente, así como la inclusión de deudas inexistentes en cualquier declaración por este impuesto o por el Impuesto sobre el Patrimonio, o su registro en los libros de registros oficiales.

Los incrementos de patrimonio no justificados se integrarán en la base liquidable general del periodo impositivo respecto del que se descubran, salvo que el sujeto pasivo pruebe suficientemente que ha sido titular de los bienes o derechos correspondientes desde una fecha anterior a la del periodo de prescripción.



```

### Artículo 45 — texto literal

```text
###### Artículo 45. Exención por reinversión.

1\. Podrán excluirse de gravamen los incrementos de patrimonio obtenidos por la transmisión de la vivienda habitual del sujeto pasivo, siempre que el importe total de la misma se reinvierta en la adquisición o rehabilitación de una nueva vivienda habitual en las condiciones que reglamentariamente se determinen.

Cuando el importe reinvertido sea inferior al total de lo percibido en la transmisión, únicamente se excluirá de tributación la parte proporcional del incremento de patrimonio obtenido que corresponda a la cantidad reinvertida.

2\. Los incrementos de patrimonio que se pongan de manifiesto en la transmisión de elementos del inmovilizado material, del intangible y de las inversiones inmobiliarias afectos a actividades empresariales o profesionales podrán excluirse de gravamen siempre que el importe total de la enajenación se reinvierta en cualquiera de los elementos antes mencionados en las mismas condiciones establecidas a efectos del Impuesto sobre Sociedades.

En el caso de que el importe de la reinversión efectuada fuese inferior al total del de la enajenación, se excluirá de gravamen la parte proporcional del incremento de patrimonio que corresponda a la cantidad invertida.

3\. Podrán excluirse de gravamen los incrementos de patrimonio que se pongan de manifiesto con ocasión de la transmisión de elementos patrimoniales por sujetos pasivos mayores de 65 años, siempre que el importe total obtenido por la transmisión se destine a constituir una renta vitalicia asegurada a su favor, con las siguientes condiciones:

a) La renta vitalicia deberá constituirse en el plazo de seis meses desde la fecha de transmisión del elemento patrimonial.

No obstante, cuando el incremento de patrimonio esté sometido a retención y el valor de transmisión minorado en el importe de la retención se destine íntegramente a constituir una renta vitalicia en el citado plazo de seis meses, el plazo para destinar el importe de la retención a la constitución de la renta vitalicia se ampliará hasta la finalización del ejercicio siguiente a aquel en el que se efectúe la transmisión.

b) El contrato de renta vitalicia deberá suscribirse entre el sujeto pasivo, que tendrá condición de beneficiario, y una entidad aseguradora.

En los contratos de renta vitalicia podrán establecerse mecanismos de reversión o períodos ciertos de prestación o fórmulas de contraseguro en caso de fallecimiento una vez constituida la renta vitalicia.

c) La renta vitalicia deberá comenzar a percibirse en el plazo de un año desde su constitución, tener una periodicidad inferior o igual al año, y el importe anual de las rentas no podrá decrecer en más de un cinco por ciento respecto del año anterior.

d) A efectos de la aplicación de la exención prevista en este apartado, el sujeto pasivo deberá comunicar a la entidad aseguradora que la renta vitalicia que se contrata constituye la reinversión del importe obtenido por la transmisión de elementos patrimoniales.

e) La cantidad máxima total cuya reinversión en la constitución de rentas vitalicias dará derecho a aplicar la exención será de 240.000 euros.

Cuando el importe reinvertido sea inferior al total obtenido en la enajenación, únicamente se excluirá de tributación la parte proporcional del incremento de patrimonio obtenido que corresponda a la cantidad reinvertida.

Si, como consecuencia de la reinversión del importe de una transmisión en una renta vitalicia, se superase, considerando las reinversiones anteriores, la cantidad de 240.000 euros, únicamente se considerará reinvertido el importe de la diferencia entre 240.000 euros y el importe de las reinversiones anteriores.

Cuando, conforme a lo dispuesto en este apartado, la reinversión no se realice en el mismo año de la enajenación, el sujeto pasivo vendrá obligado a hacer constar en la declaración del Impuesto del ejercicio en el que se obtenga el incremento de patrimonio su intención de reinvertir en las condiciones y plazos señalados.

f) La anticipación, total o parcial, de los derechos económicos derivados de la renta vitalicia constituida así como el incumplimiento de cualquiera de los requisitos recogidos en este apartado, determinará el sometimiento a gravamen del incremento de patrimonio correspondiente de acuerdo con lo establecido en el artículo 83.4.

4\. Podrán excluirse de gravamen los incrementos de patrimonio obtenidos por la transmisión de las acciones y participaciones en entidades emprendedoras que den derecho a aplicar la deducción regulada en la disposición adicional tercera de la Ley Foral 26/2016, siempre que el importe total de la misma se reinvierta en el plazo de un año, en la adquisición de acciones o participaciones en otras entidades emprendedoras que den derecho a aplicar la citada deducción.

Cuando el importe reinvertido sea inferior al total de lo percibido en la transmisión, únicamente se excluirá de tributación la parte proporcional del incremento de patrimonio obtenido que corresponda a la cantidad reinvertida.

El incumplimiento de los requisitos establecidos para aplicar la exención recogida en este apartado supondrá la obligación para el sujeto pasivo de regularizar su situación tributaria conforme a lo establecido en el artículo 83.4.

El beneficio fiscal contemplado en este apartado será incompatible para las mismas acciones o participaciones e importes en que se materialice la reinversión, con la deducción regulada en la disposición adicional tercera.4 de la Ley Foral 26/2016.






```

## Especificación y modelado

Metadata congelada del Planner (SHA-256 `62197abaddc1c07d590b62aae9fd6a9d33b2443eb43e18ae318a85defb380602`):

```catala-metadata
declaration scope NavarreReinvestmentExemption:
  # Art. 45.1: reinversión en vivienda habitual.
  input transmission_proceeds content money
  # Art. 45.1: el importe aplicado a vivienda habitual y el cumplimiento de las condiciones
  # reglamentarias llegan como hechos ya verificados desde el llamador.
  input home_reinvestment_amount content money
  input home_reinvestment_qualifies content boolean
  input reinvestment_amount content money
  # Art. 45.3: mayores de 65 años, renta vitalicia asegurada, con el tope de 240.000 euros.
  input taxpayer_completed_age content integer
  input annuity_contract_within_six_months content boolean
  input annuity_starts_within_one_year content boolean
  # Art. 45.3.b) a d): el sujeto pasivo es beneficiario, el producto es asegurado,
  # la renta es anual, decrece como máximo un 5 % y se comunica a la aseguradora.
  input taxpayer_is_annuity_beneficiary content boolean
  input annuity_is_insured content boolean
  input annuity_payment_is_annual content boolean
  input annuity_decrease_rate content decimal
  input annuity_reinvestment_notified_to_insurer content boolean
  input prior_lifetime_annuity_reinvestments content money
  # Art. 45.2 y 45.4: inmovilizado afecto y entidades emprendedoras, con plazo de un año.
  input reinvestment_in_affected_assets content boolean
  input reinvestment_in_entrepreneurial_entity_within_one_year content boolean
  input capital_gain_amount content money
  internal reinvestment_share content decimal
  internal exempt_amount content decimal
  output exempt_capital_gain content money
  output taxable_capital_gain content money

declaration scope NavarreUnjustifiedIncreases:
  # Art. 44: bienes o derechos cuya tenencia no corresponde a renta o patrimonio declarados.
  input unjustified_asset_market_value content money
  input nonexistent_liability_amount content money
  input ownership_predates_prescription_period content boolean
  output unjustified_increase_in_general_base content money
```

El prorrateo de los incrementos de patrimonio reinvertidos se compone en `decimal` y se convierte a `money` una sola vez. La reinversión vitalicia descuenta primero las reinversiones previas del máximo acumulado de 240.000 euros.

```catala
scope NavarreReinvestmentExemption:
  definition reinvestment_share equals
    if transmission_proceeds <= $0 then 0.0
    else if home_reinvestment_qualifies then
      Decimal.min of 1.0, ((decimal of home_reinvestment_amount) / (decimal of transmission_proceeds))
    else if taxpayer_completed_age > 65 and annuity_contract_within_six_months
      and annuity_starts_within_one_year and taxpayer_is_annuity_beneficiary
      and annuity_is_insured and annuity_payment_is_annual
      and annuity_decrease_rate <= 5% and annuity_reinvestment_notified_to_insurer then
      Decimal.min of 1.0,
        ((decimal of (Money.min of reinvestment_amount,
          (Money.max of $0, ($240,000 - prior_lifetime_annuity_reinvestments)))) / (decimal of transmission_proceeds))
    else if reinvestment_in_affected_assets or reinvestment_in_entrepreneurial_entity_within_one_year then
      Decimal.min of 1.0, ((decimal of reinvestment_amount) / (decimal of transmission_proceeds))
    else 0.0

  label no_qualifying_reinvestment_art_45
  definition exempt_capital_gain equals $0
  definition exempt_amount equals (decimal of capital_gain_amount) * reinvestment_share

  label qualifying_reinvestment_art_45
  exception no_qualifying_reinvestment_art_45
  definition exempt_capital_gain
  under condition home_reinvestment_qualifies
    or (taxpayer_completed_age > 65 and annuity_contract_within_six_months
      and annuity_starts_within_one_year and taxpayer_is_annuity_beneficiary
      and annuity_is_insured and annuity_payment_is_annual
      and annuity_decrease_rate <= 5% and annuity_reinvestment_notified_to_insurer)
    or reinvestment_in_affected_assets
    or reinvestment_in_entrepreneurial_entity_within_one_year
  consequence equals Money.max of $0, (money of exempt_amount)

  definition taxable_capital_gain equals capital_gain_amount - exempt_capital_gain

scope NavarreUnjustifiedIncreases:
  label unjustified_increase_art_44
  definition unjustified_increase_in_general_base equals
    Money.max of $0, (unjustified_asset_market_value + nonexistent_liability_amount)

  label prior_ownership_proven_art_44
  exception unjustified_increase_art_44
  definition unjustified_increase_in_general_base
  under condition ownership_predates_prescription_period
  consequence equals $0
```

Pendiente de aclaración legal/modelado: el límite de 240.000 euros es específico de la renta vitalicia del art. 45.3.e). La spec comparte `reinvestment_amount` entre supuestos, y no contiene la documentación de plazo de reinversión para vivienda o activos afectos; esos datos quedan a cargo del llamador.
