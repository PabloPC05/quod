> Module Navarre_attribution_regime

# W2-NA-21 — Entidades en régimen de atribución de rentas (arts. 47, 48 y 49)

## Texto legal literal

### Artículos 47 a 49 — texto literal

```text
###### Artículo 47. Entidades en régimen de atribución de rentas.

Tendrán la consideración de entidades en régimen de atribución de rentas aquellas a las que se refiere el artículo 11 de esta Ley Foral y, en particular, las entidades constituidas en el extranjero, cuya naturaleza jurídica sea idéntica o análoga a la de las entidades en atribución de rentas constituidas de acuerdo con las leyes españolas.

Las rentas correspondientes a las entidades en régimen de atribución de rentas se atribuirán a los socios, herederos, comuneros o partícipes, respectivamente, de acuerdo con lo establecido en esta Subsección 1.ª

###### Artículo 48. Calificación de la renta atribuida.

Las rentas correspondientes a las entidades en régimen de atribución tendrán, para cada uno de los socios, herederos, comuneros o partícipes a que queden atribuidas, la naturaleza derivada de la actividad o fuente de donde procedan.

###### Artículo 49. Cálculo de la renta atribuible.

1\. Para el cálculo de las rentas a atribuir a cada uno de los socios, herederos, comuneros o partícipes, se aplicarán las siguientes reglas:

1.ª Las rentas se determinarán con arreglo a las normas de este Impuesto, no resultando de aplicación las reducciones previstas en los artículos 25.2, 25.3, 32.2 y 34.6, con las siguientes especialidades:

a) La renta atribuible se determinará de conformidad con lo previsto en la normativa del Impuesto sobre Sociedades cuando todos los miembros de la entidad en régimen de atribución de rentas sean sujetos pasivos de dicho Impuesto, o contribuyentes por el Impuesto sobre la Renta de no Residentes con establecimiento permanente.

b) La determinación de la renta atribuible a los contribuyentes del Impuesto sobre la Renta de no Residentes sin establecimiento permanente se efectuará de conformidad con lo previsto en el Capítulo IV del Texto Refundido de la Ley del Impuesto sobre la Renta de no Residentes, aprobado por Real Decreto Legislativo 5/2004, de 5 de marzo.

c) Para el cálculo de la renta atribuible a los sujetos pasivos de la entidad en régimen de atribución de rentas que sean sujetos pasivos del Impuesto sobre Sociedades o contribuyentes por el Impuesto sobre la Renta de no Residentes con establecimiento permanente, o sin establecimiento permanente que no sean personas físicas, procedente de incrementos de patrimonio derivados de la transmisión de elementos patrimoniales, no resultará de aplicación lo establecido en la disposición transitoria séptima de esta Ley Foral.

2.ª La parte de renta atribuible a los socios, herederos, comuneros o partícipes, sujetos pasivos de este Impuesto o del Impuesto sobre Sociedades, que formen parte de una entidad en régimen de atribución de rentas constituida en el extranjero, se determinará de acuerdo con lo señalado en la regla 1.ª anterior.

3.ª Cuando las rentas atribuidas procedan de un país con el que España no tenga suscrito un convenio para evitar la doble imposición con cláusula de intercambio de información, no se computarán las rentas negativas que excedan de las positivas obtenidas en el mismo país y que procedan de la misma fuente. El exceso se computará en los cuatro años siguientes de acuerdo con lo señalado en esta regla 3.ª

2\. Las rentas se atribuirán a los socios, herederos, comuneros o partícipes según las normas o pactos aplicables en cada caso y, si éstos no constaran a la Administración tributaria en forma fehaciente, se atribuirán por partes iguales.

No obstante lo dispuesto en el párrafo anterior, cuando las entidades en régimen de atribución de rentas ejerzan actividades empresariales o profesionales, las rentas serán atribuidas a quienes realicen de forma habitual, personal y directa la ordenación por cuenta propia de los medios de producción y los recursos humanos afectos a tales actividades.

3\. Los miembros de la entidad en régimen de atribución de rentas que sean sujetos pasivos por este Impuesto podrán practicar en su declaración las reducciones previstas en los artículos 25.2, 25.3, 32.2 y 34.6 de esta Ley Foral.

4\. Los sujetos pasivos del Impuesto sobre Sociedades y los contribuyentes por el Impuesto sobre la Renta de no Residentes con establecimiento permanente, que sean miembros de una entidad en régimen de atribución de rentas que adquiera acciones o participaciones en instituciones de inversión colectiva, integrarán en su base imponible el importe de las rentas contabilizadas o que deban contabilizarse procedentes de las citadas acciones o participaciones. Asimismo, integrarán en su base imponible el importe de los rendimientos del capital mobiliario derivados de la cesión a terceros de capitales propios que se hubieran devengado a favor de la entidad en régimen de atribución de rentas.

> <small>Se modifican los apartados 1.1ª y 3, con efectos desde el 1 de enero de 2009, por el art. 1.5 y 6 de la Ley Foral 22/2008, de 24 de diciembre. [Ref. BOE-A-2009-3960](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-3960)</small>
```

## Especificación y modelado



Metadata congelada del Planner (SHA-256 `c65e8f2f71725caad23a60145f6b1c0e8c63e63b8b6ea1c74c66d50d668f5992`):

```catala-metadata
declaration scope NavarreAttributionRegime:
  # Art. 47: entidades en régimen de atribución, incluidas las constituidas en el extranjero.
  input entity_is_income_attribution_regime content boolean
  # Art. 48: la renta atribuida conserva la naturaleza de su fuente.
  input attributed_income_amount content money
  # Art. 49.1.3.ª: las rentas negativas que excedan de las positivas del mismo país y fuente
  # no se computan y el exceso se computa en los cuatro años siguientes.
  input positive_income_by_country_and_source content money
  input negative_income_by_country_and_source content money
  input carryforward_negative_income content money
  # Art. 49.2: reparto por partes iguales a falta de pactos fehacientes.
  input members_count content integer
  # Art. 49.2: cuando hay actividad, el llamador informa la participación atribuible al
  # miembro que organiza habitual, personal y directamente la actividad.
  input entity_carries_out_business_or_professional_activity content boolean
  input member_carries_out_activity content boolean
  input member_attribution_share content decimal
  internal equal_share content decimal
  internal attributable_amount content decimal
  output attributable_income_per_member content money
  output pending_negative_income content money
```

La pérdida negativa que supera la renta positiva del mismo país y fuente se conserva con signo positivo como saldo pendiente; la distribución igualitaria arrastra el importe en `decimal` y convierte al céntimo al final. `members_count` tiene precondición positiva; el divisor se protege ante cero como exige la edge class congelada.

```catala
scope NavarreAttributionRegime:
  definition equal_share equals 1.0 / (decimal of (Integer.max of members_count, 1))
  definition attributable_amount equals
    (decimal of attributed_income_amount) *
      (if entity_carries_out_business_or_professional_activity then
        (if member_carries_out_activity then member_attribution_share else 0.0)
       else equal_share)
  label non_attribution_entity_art_47
  definition attributable_income_per_member equals $0
  label member_income_attribution_art_47
  exception non_attribution_entity_art_47
  definition attributable_income_per_member
  under condition entity_is_income_attribution_regime
  consequence equals money of attributable_amount
  definition pending_negative_income equals
    carryforward_negative_income + Money.max of $0,
      (money of ((if negative_income_by_country_and_source < $0 then
        (decimal of $0) - (decimal of negative_income_by_country_and_source)
       else decimal of negative_income_by_country_and_source) - (decimal of positive_income_by_country_and_source)))
```

Pendiente de modelado según spec: art. 48 exige preservar la naturaleza de cada renta, pero la interfaz no declara su naturaleza; art. 49.2 aparta la atribución por partes iguales cuando miembros desarrollan la actividad, pero no hay entradas para identificarles. La salida por miembro no puede representarse de forma general con estas entradas.
