> Module Isd_comunitat_valenciana_filing_and_relationship
> Using Isd_state_tariff_and_tax

# W8-CV-01 · ISD 2026 · Comunitat Valenciana · plazos y pareja de hecho

```catala-metadata
declaration scope IsdComunitatValencianaFilingAndRelationship:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input accrual_date content date
  input partner_meets_regional_law content boolean
  input registered_partner content boolean
  input death_or_life_insurance content boolean
  input consolidation_on_death content boolean
  input filing_start_date content date
  input breach_date content optional of date
  output effective_relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  output treated_as_spouse content boolean
  output ordinary_filing_deadline content date
  output regularization_deadline content optional of date
```

## CCAA_COMUNITAT_VALENCIANA 12 ter · sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:1410-1420

###### Artículo 12 ter. Plazos de presentación.

Uno. Los documentos o declaraciones se presentarán en los siguientes plazos:

a) Cuando se trate de adquisiciones por causa de muerte, incluidas las de los beneficiarios de contratos de seguro de vida, en el de seis meses, contados desde el día del fallecimiento del causante o desde aquel en que adquiera firmeza la declaración de su fallecimiento.

El mismo plazo, a contar desde el día del fallecimiento del usufructuario o desde aquel en que adquiera firmeza la declaración de fallecimiento, será aplicable a las consolidaciones del dominio en el nudo propietario por fallecimiento del usufructuario, aunque la desmembración del dominio se hubiese realizado por acto inter vivos.

b) En los demás supuestos, en el de un mes, contado desde el día en que se cause el acto o contrato.

Dos. Salvo que específicamente se establezca otra cosa, cuando con posterioridad a la aplicación de un beneficio fiscal se produzca la pérdida del derecho a su aplicación por incumplimiento de los requisitos a que estuviese condicionado, se deberá presentar la autoliquidación correspondiente en el plazo de un mes contado desde el día en que se hubiera producido el incumplimiento. La regularización que se practique incluirá la parte del impuesto que se hubiere dejado de ingresar como consecuencia de la aplicación del beneficio fiscal, así como los intereses de demora.

## CCAA_COMUNITAT_VALENCIANA 12 quáter · sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:1426-1428

###### Artículo 12 quáter. Asimilación a cónyuges de las parejas de hecho en el Impuesto sobre Sucesiones y Donaciones.

Se asimilan a cónyuges los miembros de parejas de hecho cuya unión cumpla los requisitos establecidos en la Ley 5/2012, de 15 de octubre, de la Generalitat, de uniones de hecho formalizadas de la Comunitat Valenciana, y se encuentren inscritas en el Registro de Uniones de Hecho Formalizadas de la Comunitat Valenciana o registros análogos establecidos por otras administraciones públicas del Estado español, de países pertenecientes a la Unión Europea o el Espacio Económico Europeo, o de terceros países.

## W8-CV-01 · ADR 082

```catala
scope IsdComunitatValencianaFilingAndRelationship:
  assertion accrual_date >= |2026-01-01| and accrual_date <= |2026-12-31|
  assertion filing_start_date >= accrual_date
  assertion (match breach_date with pattern
    -- Absent: true
    -- Present content breach: breach >= accrual_date)

  definition treated_as_spouse equals partner_meets_regional_law and registered_partner
  label civil_group
  definition effective_relationship_group equals relationship_group
  exception civil_group
  definition effective_relationship_group under condition treated_as_spouse
  consequence equals GroupII

  definition ordinary_filing_deadline equals
    if death_or_life_insurance or consolidation_on_death
    then Date.add_round_down of filing_start_date, 6 month
    else Date.add_round_down of filing_start_date, 1 month

  definition regularization_deadline equals
    match breach_date with pattern
    -- Absent: Absent
    -- Present content breach: Present content (Date.add_round_down of breach, 1 month)
```
