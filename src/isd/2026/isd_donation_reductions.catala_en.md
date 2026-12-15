> Module Isd_donation_reductions

# W5-ISD-04 — Base liquidable de la donación: reducciones estatales del art. 20 inter vivos y competencia normativa autonómica (art. 48 de la Ley 22/2009)

Texto literal copiado de `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (Ley 29/1987, de 18 de diciembre,
del Impuesto sobre Sucesiones y Donaciones; commit `ecc4d995586c21893790b4a1b83594d88cdb9b58`) y de
`sources/aux/2026/BOE-A-2009-20375.md` (Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de
financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía; commit
`52f471acaaa29b4edb7a2f2d197186acfdeebf6e`). Ambos ficheros están fijados en `sources/MANIFEST.json` y
ninguno de los dos preceptos figura en la lista de reformas con efectos 1 de enero de 2027 que recoge
`sources/README.md`, de modo que la redacción transcrita es la vigente en el ejercicio 2026 y no hace falta
ninguna instantánea `pre2027/`.

El módulo publica tres *scope* de la base liquidable de la donación. `IsdFamilyBusinessDonationReduction`
(art. 20.6) y `IsdHistoricalHeritageDonationReduction` (art. 20.7) cuantifican cada una su reducción del 95
por 100 del valor de adquisición y publican además su aplicabilidad, para que el módulo que califica la
operación —`IsdTransferClassification`, ADR 012 §2— pueda encadenar el hecho sin repetir las condiciones.
`IsdDonationTaxableBaseReductions` (arts. 20.1, 20.5 y 48.1 de la Ley 22/2009) recibe las reducciones ya
cuantificadas del Estado y de la Comunidad Autónoma, las aplica en el orden que fija el art. 20.1 y devuelve
la base liquidable.

La `catala-metadata` es la que congeló el Planner (huella
`0f94ab2c065df5f3809afdc33bd841ff1228e223955645ff29b3970325c262d0`, `docs/wave5_backlog/isd_donaciones.json`),
recongelada tras el arbitraje de ADR 031 §3.1 para que el apartado 6 reciba el parentesco del donatario,
que el texto pone en su supuesto igual que el apartado 7; no lleva sub-scopes y se reproduce completa y sin
cambios.

## Artículo 20. Base liquidable.

1\. En las adquisiciones gravadas por este impuesto, la base liquidable se obtendrá aplicando en la base imponible las reducciones que, conforme a lo previsto en la Ley 21/2001, de 27 de diciembre, por la que se regulan las medidas fiscales y administrativas del nuevo sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma. Estas reducciones se practicarán por el siguiente orden: en primer lugar, las del Estado y, a continuación, las de las Comunidades Autónomas.

5\. En las adquisiciones por título de donación o equiparable, si la Comunidad Autónoma no hubiese regulado las reducciones a que se refiere el apartado 1 o no resultase aplicable a los sujetos pasivos la normativa propia de la Comunidad, la base liquidable coincidirá, en todo caso, con la imponible, salvo lo dispuesto en los siguientes apartados y en la disposición final primera.

6\. En los casos de transmisión de participaciones "ínter vivos", en favor del cónyuge, descendientes o adoptados, de una empresa individual, un negocio profesional o de participaciones en entidades del donante a los que sea de aplicación la exención regulada en el apartado octavo del artículo 4 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, se aplicará una reducción en la base imponible para determinar la liquidable del 95 por 100 del valor de adquisición, siempre que concurran las condiciones siguientes:

a) Que el donante tuviese sesenta y cinco o más años o se encontrase en situación de incapacidad permanente, en grado de absoluta o gran invalidez.

b) Que, si el donante viniere ejerciendo funciones de dirección, dejara de ejercer y de percibir remuneraciones por el ejercicio de dichas funciones desde el momento de la transmisión.

A estos efectos, no se entenderá comprendida entre las funciones de dirección la mera pertenencia al Consejo de Administración de la sociedad.

c) En cuanto al donatario, deberá mantener lo adquirido y tener derecho a la exención en el Impuesto sobre el Patrimonio durante los diez años siguientes a la fecha de la escritura pública de donación, salvo que falleciera dentro de este plazo.

Asimismo, el donatario no podrá realizar actos de disposición y operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición. Dicha obligación también resultará de aplicación en los casos de adquisiciones "mortis causa" a que se refiere la letra c) del apartado 2 de este artículo.

En el caso de no cumplirse los requisitos a que se refiere el presente apartado, deberá pagarse la parte del impuesto que se hubiere dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora.

7\. La misma reducción en la base imponible regulada en el apartado anterior y con las condiciones señaladas en sus letras a) y c) se aplicará, en caso de donación, a favor del cónyuge, descendientes o adoptados, de los bienes comprendidos en los apartados uno, dos y tres del artículo 4 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, en cuanto integrantes del Patrimonio Histórico Español o del Patrimonio Histórico o Cultural de las Comunidades Autónomas.

A los efectos de las adquisiciones gratuitas de los bienes integrantes del Patrimonio Histórico Español o del Patrimonio Histórico o Cultural de las Comunidades Autónomas, se considerará que el donatario no vulnera el deber de mantenimiento de lo adquirido cuando done, de forma pura, simple e irrevocable, los bienes adquiridos con reducción de la base imponible del impuesto al Estado o a las demás Administraciones públicas territoriales o institucionales.

El incumplimiento de los requisitos exigidos llevará consigo el pago del impuesto dejado de ingresar y los correspondientes intereses de demora.

## Artículo 48 de la Ley 22/2009. Alcance de las competencias normativas en el Impuesto sobre Sucesiones y Donaciones.

1\. En el Impuesto sobre Sucesiones y Donaciones, las Comunidades Autónomas podrán asumir competencias normativas sobre:

a) Reducciones de la base imponible: Las Comunidades Autónomas podrán crear, tanto para las transmisiones ``ínter vivos´´, como para las mortis causa, las reducciones que consideren convenientes, siempre que respondan a circunstancias de carácter económico o social propias de la Comunidad Autónoma de que se trate.

Asimismo, las Comunidades Autónomas podrán regular las establecidas por la normativa del Estado, manteniéndolas en condiciones análogas a las establecidas por éste o mejorándolas mediante el aumento del importe o del porcentaje de reducción, la ampliación de las personas que puedan acogerse a la misma o la disminución de los requisitos para poder aplicarla.

Cuando las Comunidades Autónomas creen sus propias reducciones, éstas se aplicarán con posterioridad a las establecidas por la normativa del Estado. Si la actividad de la Comunidad Autónoma consistiese en mejorar una reducción estatal, la reducción mejorada sustituirá, en esa Comunidad Autónoma, a la reducción estatal. A estos efectos, las Comunidades Autónomas, al tiempo de regular las reducciones aplicables deberán especificar si la reducción es propia o consiste en una mejora de la del Estado.

b) Tarifa del impuesto.

c) Cuantías y coeficientes del patrimonio preexistente.

d) Deducciones y bonificaciones de la cuota.

Las deducciones y bonificaciones aprobadas por las Comunidades Autónomas resultarán, en todo caso, compatibles con las deducciones y bonificaciones establecidas en la normativa estatal reguladora del impuesto y no podrán suponer una modificación de las mismas. Estas deducciones y bonificaciones autonómicas se aplicarán con posterioridad a las reguladas por la normativa del Estado.

2\. Las Comunidades Autónomas también podrán regular los aspectos de gestión y liquidación. No obstante, el Estado retendrá la competencia para establecer el régimen de autoliquidación del impuesto con carácter obligatorio en las diferentes Comunidades Autónomas, implantando éste conforme cada Administración autonómica vaya estableciendo un servicio de asistencia al contribuyente para cumplimentar la autoliquidación del impuesto.

## Metadatos congelados por el Planner

```catala-metadata
# Art. 20 de la Ley 29/1987 en lo que alcanza a la donación (apartados 1, 5, 6 y 7) y art. 48.1
# de la Ley 22/2009, que reparte la competencia normativa sobre las reducciones entre el Estado
# y las Comunidades Autónomas.
declaration enumeration IsdReductionOrigin:
  -- State
  -- RegionalOwn
  -- RegionalImprovementOfStateReduction

declaration structure IsdDonationReduction:
  data reduction_amount content money
  data reduction_origin content IsdReductionOrigin
  # Art. 48.1.a) de la Ley 22/2009: «Si la actividad de la Comunidad Autónoma consistiese en
  # mejorar una reducción estatal, la reducción mejorada sustituirá, en esa Comunidad Autónoma,
  # a la reducción estatal». Importe de la reducción estatal que esta reducción autonómica
  # sustituye; `Absent` en las reducciones propias y en las estatales.
  data replaced_state_reduction_amount content optional of money

declaration scope IsdFamilyBusinessDonationReduction:
  # Art. 20.6 ISD: «En los casos de transmisión de participaciones "ínter vivos", en favor del
  # cónyuge, descendientes o adoptados, de una empresa individual, un negocio profesional o de
  # participaciones en entidades del donante [...] se aplicará una reducción en la base imponible
  # para determinar la liquidable del 95 por 100 del valor de adquisición». El parentesco del
  # donatario forma parte del supuesto, igual que en el apartado 7, y se declara con la misma
  # entrada que allí (ADR 031 §4).
  input donee_relationship_within_allowed_degrees content boolean
  input donated_business_acquisition_value content money
  # Art. 20.6.a) ISD: «Que el donante tuviese sesenta y cinco o más años o se encontrase en
  # situación de incapacidad permanente, en grado de absoluta o gran invalidez». La edad entra
  # ya calculada con `Fiscal_types.CompletedAge` a la fecha de la donación (ADR 002 y ADR 003
  # §1.3); «sesenta y cinco o más años» es `completed_age >= 65`.
  input donor_completed_age content integer
  input donor_permanent_absolute_or_greater_disability content boolean
  # Art. 20.6.b) ISD: dejar de ejercer y de percibir remuneraciones por las funciones de
  # dirección desde el momento de la transmisión.
  input donor_ceased_director_functions_and_remuneration content boolean
  # Art. 20.6.c) ISD: mantener lo adquirido y tener derecho a la exención del Impuesto sobre el
  # Patrimonio durante los diez años siguientes a la escritura pública de donación.
  input donee_keeps_assets_and_wealth_tax_exemption content boolean
  # Art. 20.6 ISD: la exención del apartado octavo del art. 4 de la Ley 19/1991, de 6 de junio,
  # no está fijada en `sources/`: entra como hecho acreditado del llamador (ADR 012).
  input assets_covered_by_wealth_tax_business_exemption content boolean
  internal conditions_met content boolean
  output family_business_reduction_applies content boolean
  output family_business_reduction content money

declaration scope IsdHistoricalHeritageDonationReduction:
  # Art. 20.7 ISD: «La misma reducción en la base imponible regulada en el apartado anterior y
  # con las condiciones señaladas en sus letras a) y c) se aplicará, en caso de donación, a
  # favor del cónyuge, descendientes o adoptados, de los bienes comprendidos en los apartados
  # uno, dos y tres del artículo 4 de la Ley 19/1991 [...] en cuanto integrantes del Patrimonio
  # Histórico Español o del Patrimonio Histórico o Cultural de las Comunidades Autónomas».
  input donated_cultural_assets_value content money
  input donor_completed_age content integer
  input donor_permanent_absolute_or_greater_disability content boolean
  input donee_keeps_assets_and_wealth_tax_exemption content boolean
  input donee_relationship_within_allowed_degrees content boolean
  input assets_covered_by_historical_heritage_protection content boolean
  output historical_heritage_reduction_applies content boolean
  output historical_heritage_reduction content money

declaration scope IsdDonationTaxableBaseReductions:
  # Art. 20.5 ISD: «En las adquisiciones por título de donación o equiparable, si la Comunidad
  # Autónoma no hubiese regulado las reducciones a que se refiere el apartado 1 o no resultase
  # aplicable a los sujetos pasivos la normativa propia de la Comunidad, la base liquidable
  # coincidirá, en todo caso, con la imponible, salvo lo dispuesto en los siguientes apartados
  # y en la disposición final primera».
  input regional_reductions_regulated content boolean
  input regional_regulation_applicable content boolean
  # Art. 20.1 ISD: «Estas reducciones se practicarán por el siguiente orden: en primer lugar,
  # las del Estado y, a continuación, las de las Comunidades Autónomas».
  input taxable_base_before_reductions content money
  input state_reductions content list of IsdDonationReduction
  input regional_reductions content list of IsdDonationReduction
  internal state_reductions_total content money
  internal replaced_state_reductions_total content money
  internal state_reductions_applied content money
  internal regional_reductions_applied content money
  output regional_reductions_apply content boolean
  output taxable_base_after_state_reductions content money
  # Art. 20 ISD: la base liquidable de la donación una vez practicadas las reducciones del
  # Estado y de la Comunidad Autónoma, sin que el texto permita que resulte negativa.
  output taxable_base content money
```

## Implementación

```catala
scope IsdFamilyBusinessDonationReduction:
  # Art. 20.6 ISD: el parentesco del donatario es parte del supuesto —«en favor del cónyuge,
  # descendientes o adoptados»—, no una condición de las letras a) a c); las condiciones son esas
  # tres letras, más la exención del apartado octavo del art. 4 de la Ley 19/1991 que el precepto
  # exige en su oración principal. Todo concurre copulativamente («siempre que concurran las
  # condiciones siguientes»), así que se encadena con `and` y no es una excepción de nada (ADR 031
  # §3.2). La letra a) es disyuntiva por dentro: basta la edad o la incapacidad permanente absoluta
  # o de gran invalidez, y la edad ya llega calculada en años cumplidos, de modo que «sesenta y
  # cinco o más años» es `>= 65` (ADR 002).
  definition conditions_met equals
    donee_relationship_within_allowed_degrees
    and assets_covered_by_wealth_tax_business_exemption
    and (donor_completed_age >= 65 or donor_permanent_absolute_or_greater_disability)
    and donor_ceased_director_functions_and_remuneration
    and donee_keeps_assets_and_wealth_tax_exemption

  definition family_business_reduction_applies equals
    conditions_met

  # Art. 20.6 ISD: «una reducción [...] del 95 por 100 del valor de adquisición». Es un solo
  # producto sobre `money` y redondea una única vez al céntimo, así que no hay cadena que
  # arrastrar en `decimal` (ADR 003 §3.c.2). El suelo de $0 impide que un valor de adquisición
  # negativo del llamador se convierta en una reducción negativa que engorde la base (ADR 003
  # §4.1). El art. 20.6, párrafo último, no se modela: fija el pago de lo dejado de ingresar y
  # los intereses de demora si se incumplen los requisitos, y no es un importe de la base.
  definition family_business_reduction equals
    if conditions_met then
      Money.max of $0, (donated_business_acquisition_value * 95%)
    else $0
```

```catala
scope IsdHistoricalHeritageDonationReduction:
  # Art. 20.7 ISD: la reducción es «la misma» y con «las condiciones señaladas en sus letras a)
  # y c)», es decir, la edad o la incapacidad del donante y el mantenimiento de lo adquirido con
  # derecho a la exención del Impuesto sobre el Patrimonio. La letra b) del apartado 6 —el cese
  # en las funciones de dirección y en sus remuneraciones— no se exige aquí porque el precepto no
  # la nombra. Se añaden los dos requisitos propios del apartado 7: el parentesco del donatario
  # («a favor del cónyuge, descendientes o adoptados») y que los bienes estén integrados en el
  # Patrimonio Histórico Español o en el autonómico.
  definition historical_heritage_reduction_applies equals
    donee_relationship_within_allowed_degrees
    and assets_covered_by_historical_heritage_protection
    and (donor_completed_age >= 65 or donor_permanent_absolute_or_greater_disability)
    and donee_keeps_assets_and_wealth_tax_exemption

  # Art. 20.7 ISD, que se remite al 20.6: el 95 por 100 del valor de los bienes culturales
  # donados, un solo producto sobre `money` y con el mismo suelo de $0 (ADR 003 §3.c.2 y §4.1).
  # El párrafo segundo del apartado 7 y el párrafo último no se modelan: describen cuándo no se
  # vulnera el deber de mantenimiento y el pago de lo dejado de ingresar, no importes de la base.
  definition historical_heritage_reduction equals
    if historical_heritage_reduction_applies then
      Money.max of $0, (donated_cultural_assets_value * 95%)
    else $0
```

```catala
scope IsdDonationTaxableBaseReductions:
  # Art. 20.5 ISD, en relación con el art. 48.1.a) de la Ley 22/2009: las reducciones de la
  # Comunidad se practican solo si la Comunidad las ha regulado y si su normativa resulta
  # aplicable al sujeto pasivo. El art. 20.5 deja a salvo «lo dispuesto en los siguientes
  # apartados», de modo que las reducciones estatales de los apartados 6 y 7 se siguen aplicando
  # aunque la Comunidad no haya regulado nada: por eso este booleano no toca la lista estatal.
  definition regional_reductions_apply equals
    regional_reductions_regulated and regional_regulation_applicable

  # Art. 20.1 ISD: las reducciones estatales, cada sumando con su suelo de $0 (ADR 003 §4.1).
  definition state_reductions_total equals
    Money.sum of
      (map each reduction among state_reductions to
        Money.max of $0, reduction.reduction_amount)

  # Art. 48.1.a) de la Ley 22/2009: «la reducción mejorada sustituirá, en esa Comunidad
  # Autónoma, a la reducción estatal». Lo que se sustituye es el importe que la propia reducción
  # autonómica declara en `replaced_state_reduction_amount`; el campo es `Absent` en las
  # reducciones propias y en las estatales, así que el patrón de la lista basta y la estructura
  # no necesita un cruce por origen. Si la normativa autonómica no se aplica, no hay mejora que
  # sustituya y el importe estatal se resta en cero.
  definition replaced_state_reductions_total equals
    if regional_reductions_apply then
      Money.sum of
        (map each reduction among regional_reductions to
          match reduction.replaced_state_reduction_amount with pattern
          -- Absent: $0
          -- Present content replaced_amount: Money.max of $0, replaced_amount)
    else $0

  # Art. 20.1 ISD: primero las del Estado. La reducción estatal aplicada es la que queda después
  # de descontar lo que una mejora autonómica sustituye, sin bajar de $0, y se limita a la parte
  # positiva de la base imponible para que la liquidable no resulte negativa (ADR 003 §4.1).
  definition state_reductions_applied equals
    Money.min of
      (Money.max of $0, (state_reductions_total - replaced_state_reductions_total)),
      (Money.max of $0, taxable_base_before_reductions)

  definition taxable_base_after_state_reductions equals
    Money.max of $0, (taxable_base_before_reductions - state_reductions_applied)

  # Art. 20.1 ISD: «y, a continuación, las de las Comunidades Autónomas». Las autonómicas se
  # practican sobre lo que queda después de las estatales, con el mismo suelo de $0 por sumando.
  definition regional_reductions_applied equals
    if regional_reductions_apply then
      Money.min of
        (Money.sum of
          (map each reduction among regional_reductions to
            Money.max of $0, reduction.reduction_amount)),
        (Money.max of $0, taxable_base_after_state_reductions)
    else $0

  # Art. 20 ISD: la base liquidable no puede quedar por debajo de cero. Todas las operaciones son
  # sumas y restas de importes legales, exactas en `money`: la única conversión de redondeo es la
  # del producto del 95 por 100 de los dos *scope* anteriores (ADR 003 §3.c.2 y §4.1).
  definition taxable_base equals
    Money.max of $0, (taxable_base_after_state_reductions - regional_reductions_applied)
```

## Notas de modelado

1. **Orden de las reducciones (art. 20.1 ISD).** El precepto enumera el orden y el módulo lo respeta
   sin reordenar: las estatales minoran la base imponible y las autonómicas se aplican sobre el
   resultado. El `internal` `taxable_base_after_state_reductions` publica ese paso intermedio porque
   es la magnitud sobre la que el art. 48.1.a) de la Ley 22/2009 hace operar la sustitución.

2. **Sustitución frente a acumulación (art. 48.1.a) de la Ley 22/2009).** Una reducción autonómica
   que mejora una estatal no se suma a ella: la sustituye. El reparto lo decide el llamador al
   rellenar `reduction_origin` y `replaced_state_reduction_amount`, que el texto obliga a declarar
   («deberán especificar si la reducción es propia o consiste en una mejora de la del Estado»). El
   *scope* no adivina el origen ni reordena las listas.

3. **La donación sin reducciones autonómicas (art. 20.5 ISD).** Cuando la Comunidad no ha regulado
   reducciones o su normativa no resulta aplicable, la base liquidable coincide con la imponible
   «salvo lo dispuesto en los siguientes apartados y en la disposición final primera». Los
   apartados 6 y 7 son reducciones estatales y se aplican igual; solo se desactivan las autonómicas.

4. **Hechos que no están en `sources/`.** La exención del apartado octavo del art. 4 de la Ley
   19/1991 y los apartados uno, dos y tres del mismo artículo no están fijados en `sources/`: entran
   como booleanos del llamador (ADR 012 §10). Tampoco se computa el plazo de diez años del art.
   20.6.c): se recibe ya valorado si el donatario mantuvo lo adquirido y tuvo derecho a la exención
   (ADR 003 §4.2), y el `internal` del contrato no pide fechas.

5. **Redondeo único (ADR 003 §3.d).** Cada reducción es un solo producto `valor * 95%` sobre `money`,
   que redondea una vez al céntimo. Las sumas, la sustitución y las minoraciones de la base son sumas
   y restas de importes legales, exactas en `money`. No hay ningún intermedio en `decimal` porque no
   hay ningún cociente ni ningún producto encadenado.

6. **Fuera de alcance.** La disposición final primera del ISD (desmembraciones, usufructo y nuda
   propiedad) queda fuera, como el art. 20.5 advierte al salvarla. Las reducciones estatales de la
   disposición final primera y las que no se modelan en la oleada llegan compuestas por el llamador
   dentro de la lista `state_reductions`; ningún *scope* del fragmento publica esa lista completa.

7. **El parentesco del donatario en el apartado 6 (ADR 031 §3.1 y §3.2).** El art. 20.6 concede la
   reducción a la transmisión «en favor del cónyuge, descendientes o adoptados», de modo que el
   parentesco es parte del supuesto y no una cuarta condición de las letras a) a c). Se declara con la
   misma entrada que el apartado 7 —`donee_relationship_within_allowed_degrees`— y `conditions_met` lo
   encadena con `and`, como el resto: no es una excepción ni un límite de un `Conflict`, y un donatario
   fuera de esos grados deja la reducción en `$0`.
