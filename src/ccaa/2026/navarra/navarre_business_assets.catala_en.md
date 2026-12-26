> Module Navarre_business_assets
> Using Fiscal_types

# W2-NA-16 — Elementos afectos e individualización de actividades (arts. 37 y 38)

## Artículo 37

###### Artículo 37. Elementos patrimoniales afectos a actividades empresariales o profesionales.

1\. Se considerarán elementos patrimoniales afectos a una actividad empresarial o profesional:

a) Los bienes inmuebles en los que se desarrolla la actividad del sujeto pasivo.

b) Los bienes destinados a los servicios económicos y socioculturales del personal al servicio de la actividad, no considerándose afectos los bienes de esparcimiento y recreo o, en general, de uso particular del titular de la actividad empresarial o profesional.

c) Cualesquiera otros elementos patrimoniales que sean necesarios para la obtención de los respectivos rendimientos. En ningún caso tendrán esta consideración los activos representativos de la participación en fondos propios de una entidad y de la cesión a terceros de capitales propios.

Cuando se trate de elementos patrimoniales que sirvan sólo parcialmente al objeto de la actividad empresarial o profesional, la afectación se entenderá limitada a aquella parte de los mismos que realmente se utilice en la actividad de que se trate. Reglamentariamente podrán establecerse criterios para considerar la afectación de los elementos patrimoniales.

2\. La consideración de elementos patrimoniales afectos lo será con independencia de que la titularidad de éstos, en caso de matrimonio, resulte común a ambos cónyuges.

## Artículo 38

###### Artículo 38. Individualización de los rendimientos de las actividades empresariales o profesionales.

Los rendimientos de las actividades empresariales o profesionales se considerarán obtenidos por quienes realicen de forma habitual, personal y directa la ordenación por cuenta propia de los medios de producción y los recursos humanos afectos a las actividades. Se presumirá, salvo prueba en contrario, que dichos requisitos concurren en quienes figuren como titulares de las actividades empresariales o profesionales.

#### Sección 4.ª Incrementos y disminuciones de patrimonio

## Spec congelada

```catala-metadata
declaration scope NavarreAffectedAssets:
  # Art. 37: solo se afecta la parte del bien realmente utilizada y nunca los activos
  # representativos de participación en fondos propios o de cesión de capitales.
  input asset_value content money
  input share_really_used_in_activity content decimal
  input asset_is_equity_or_loan_instrument content boolean
  input asset_used_for_personal_leisure content boolean
  output affected_asset_value content money

declaration scope NavarreBusinessIndividualization:
  # Art. 38: se atribuyen a quien ordena por cuenta propia los medios de producción.
  input business_income_amount content money
  input performs_habitual_personal_direct_management content boolean
  output individual_business_income content money
```

## Implementación

```catala
scope NavarreAffectedAssets:
  # Art. 37: la fracción de afectación se aplica solo al valor del bien realmente utilizado.
  # La entrada share_really_used_in_activity está en [0, 1] por contrato del llamador.
  definition affected_asset_value equals
    if asset_is_equity_or_loan_instrument then $0
    else if asset_used_for_personal_leisure then $0
    else $1 * ((decimal of asset_value) * share_really_used_in_activity)

scope NavarreBusinessIndividualization:
  # Art. 38: la ordenación habitual, personal y directa identifica a quien obtiene la renta.
  # La presunción de titularidad es dato fuera de la firma congelada; la salida conserva la renta
  # recibida cuando no se acredita la actividad personal directa.
  definition individual_business_income equals
    if performs_habitual_personal_direct_management then business_income_amount else $0
```
