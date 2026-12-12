> Module Lis_tax_rate
> Using Fiscal_types
> Using Fiscal_math

# W4-IS-06 — Tipo de gravamen: tipo general, escala de micropymes y tipos reducidos, con las especialidades de 2026

El artículo 29.1 de la LIS fija el tipo general del Impuesto sobre Sociedades, una escala con dos
tipos para las entidades de menor cifra de negocios, un tipo propio para las entidades del artículo
101 y el tipo de las entidades de nueva creación. La disposición transitoria 44.ª añade, para los
períodos impositivos que se inicien dentro de 2026, las cuantías que desplazan las del cuerpo del
artículo; este módulo implementa esa redacción, que es la vigente en el ejercicio (ADR 011 §1).

Texto literal copiado sin modificar de `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (Ley 27/2014,
de 27 de noviembre, del Impuesto sobre Sociedades, BOE-A-2014-12328, texto consolidado fijado en
`sources/MANIFEST.json` con el commit `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`).

El `scope` decide qué régimen de tipos alcanza a la entidad y publica cuatro salidas: el tipo único
cuando la entidad tributa a un solo tipo, la escala cuando le alcanza la escala de micropymes y dos
booleanos que dicen cuál de las dos salidas rige. La aritmética de la escala no vive aquí: se aplica
con `Fiscal_math.ProgressiveScale`, que recibe la lista de `Fiscal_math.ScaleBracket` que este
módulo publica.

## 1. Artículo 29. El tipo de gravamen

###### Artículo 29. El tipo de gravamen.

1\. El tipo general de gravamen para los contribuyentes de este Impuesto será el 25 por ciento, excepto para las entidades cuyo importe neto de la cifra de negocios del período impositivo inmediato anterior sea inferior a 1 millón de euros que aplicarán los tipos que se indican en la siguiente escala, salvo que de acuerdo con lo previsto en este artículo deban tributar a un tipo diferente del general:

a) Por la parte de base imponible comprendida entre 0 y 50.000 euros, al tipo del 17 por ciento.

b) Por la parte de base imponible restante, al tipo del 20 por ciento.

Cuando el período impositivo tenga una duración inferior al año, la parte de la base imponible que tributará al tipo del 17 por ciento será la resultante de aplicar a 50.000 euros la proporción en la que se hallen el número de días del período impositivo entre 365 días, o la base imponible del período impositivo cuando esta fuera inferior.

A estos efectos, el importe neto de la cifra de negocios se determinará con arreglo a lo dispuesto en los apartados 2 y 3 del artículo 101 de esta ley.

No obstante, las entidades que cumplan las previsiones previstas en el artículo 101 de esta ley tributarán al tipo del 20 por ciento, excepto si de acuerdo con lo previsto en este artículo deban tributar a un tipo diferente del general.

Finalmente, las entidades de nueva creación que realicen actividades económicas tributarán, en el primer período impositivo en que la base imponible resulte positiva y en el siguiente, al tipo del 15 por ciento, excepto si, de acuerdo con lo previsto en este artículo, deban tributar a un tipo inferior.

A estos efectos, no se entenderá iniciada una actividad económica:

a) Cuando la actividad económica hubiera sido realizada con carácter previo por otras personas o entidades vinculadas en el sentido del artículo 18 de esta ley y transmitida, por cualquier título jurídico, a la entidad de nueva creación.

b) Cuando la actividad económica hubiera sido ejercida, durante el año anterior a la constitución de la entidad, por una persona física que ostente una participación, directa o indirecta, en el capital o en los fondos propios de la entidad de nueva creación superior al 50 por ciento.

No tendrán la consideración de entidades de nueva creación aquellas que formen parte de un grupo en los términos establecidos en el artículo 42 del Código de Comercio, con independencia de la residencia y de la obligación de formular cuentas anuales consolidadas.

Los tipos de gravamen del 20 por ciento, 17 por ciento y del 15 por ciento previstos en este apartado no resultarán de aplicación a aquellas entidades que tengan la consideración de entidad patrimonial, en los términos establecidos en el apartado 2 del artículo 5 de esta ley.

2\. Las sociedades cooperativas fiscalmente protegidas tributarán a los tipos de gravamen resultantes de minorar en tres puntos porcentuales los tipos de gravamen previstos en el apartado anterior, siempre que el tipo resultante no supere el 20 por ciento, excepto por lo que se refiere a los resultados extracooperativos que tributarán a los tipos previstos en el apartado anterior.

Las cooperativas de crédito y cajas rurales tributarán a los tipos de gravamen previstos en el apartado anterior, excepto por lo que se refiere a los resultados extracooperativos, que tributarán al tipo del 30 por ciento.

3\. Tributarán al 10 por ciento las entidades a las que sea de aplicación el régimen fiscal establecido en la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo.

4\. Tributarán al tipo del 1 por ciento:

a) Las sociedades de inversión de capital variable reguladas por la Ley 35/2003, de 4 de noviembre, de Instituciones de Inversión Colectiva, siempre que el número de accionistas requerido sea, como mínimo, el previsto en su artículo 9.4.

A los efectos de la aplicación del tipo de gravamen establecido en este apartado, para determinar el número mínimo de accionistas a que se refiere el párrafo anterior se seguirán las siguientes reglas:

1.° Se computarán exclusivamente aquellos accionistas que sean titulares de acciones por importe igual o superior a 2.500 euros determinado de acuerdo con el valor liquidativo correspondiente a la fecha de adquisición de las acciones.

Además, tratándose de sociedades de inversión de capital variable por compartimentos, a efectos de determinar el número mínimo de accionistas de cada compartimento se computarán exclusivamente aquellos accionistas que sean titulares de acciones por importe igual o superior a 12.500 euros, determinado conforme a lo previsto en el párrafo anterior.

2.° El número mínimo de accionistas determinado conforme a lo previsto en el número 1.° anterior deberá concurrir durante el número de días que represente al menos las tres cuartas partes del período impositivo.

Lo previsto en los cuatro párrafos anteriores no se aplicará a las sociedades de inversión libre ni a las sociedades cuyos accionistas sean exclusivamente otras instituciones de inversión colectiva, a que se refiere el apartado 5 del artículo 6 del Reglamento de desarrollo de la Ley 35/2003, de 4 de noviembre, de instituciones de inversión colectiva, aprobado por el Real Decreto 1082/2012, de 13 de julio, ni a las sociedades de inversión de capital variable índice cotizadas a que se refiere el artículo 79 de dicho Reglamento.

Los apartados 2 a 4 del artículo quedan transcritos arriba y **fuera del `scope`**, junto con los
apartados 5 a 7, que no forman parte del texto fijado de este ticket: el régimen de las sociedades
cooperativas fiscalmente protegidas y de las cooperativas de crédito y cajas rurales (apartado 2),
el de las entidades de la Ley 49/2002 (apartado 3), el de las instituciones de inversión colectiva
(apartado 4), los tipos del 1 y del 0 por ciento de las instituciones de inversión colectiva y los
fondos de pensiones (apartado 5), el 30 por ciento de las entidades de crédito y de hidrocarburos
(apartado 6) y el de la Zona Especial Canaria (apartado 7). Quedan fuera por razón de la materia,
como fija el ADR 011 §1, y sus cuantías no se usan en ninguna definición de este módulo.

## 2. Artículo 101. Ámbito de aplicación. Cifra de negocios

###### Artículo 101. Ámbito de aplicación. Cifra de negocios.

1\. Los incentivos fiscales establecidos en este capítulo se aplicarán siempre que el importe neto de la cifra de negocios habida en el período impositivo inmediato anterior sea inferior a 10 millones de euros.

No obstante, dichos incentivos no resultarán de aplicación cuando la entidad tenga la consideración de entidad patrimonial en los términos establecidos en el apartado 2 del artículo 5 de esta Ley.

2\. Cuando la entidad fuere de nueva creación, el importe de la cifra de negocios se referirá al primer período impositivo en que se desarrolle efectivamente la actividad. Si el período impositivo inmediato anterior hubiere tenido una duración inferior al año, o la actividad se hubiere desarrollado durante un plazo también inferior, el importe neto de la cifra de negocios se elevará al año.

3\. Cuando la entidad forme parte de un grupo de sociedades en el sentido del artículo 42 del Código de Comercio, con independencia de la residencia y de la obligación de formular cuentas anuales consolidadas, el importe neto de la cifra de negocios se referirá al conjunto de entidades pertenecientes a dicho grupo, teniendo en cuenta las eliminaciones e incorporaciones que correspondan por aplicación de la normativa contable. Igualmente se aplicará este criterio cuando una persona física por sí sola o conjuntamente con el cónyuge u otras personas físicas unidas por vínculos de parentesco en línea directa o colateral, consanguínea o por afinidad, hasta el segundo grado inclusive, se encuentren con relación a otras entidades de las que sean socios en alguna de las situaciones a que se refiere el artículo 42 del Código de Comercio, con independencia de la residencia de las entidades y de la obligación de formular cuentas anuales consolidadas.

4\. Los incentivos fiscales establecidos en este capítulo también serán de aplicación en los 3 períodos impositivos inmediatos y siguientes a aquel período impositivo en que la entidad o conjunto de entidades a que se refiere el apartado anterior, alcancen la referida cifra de negocios de 10 millones de euros, determinada de acuerdo con lo establecido en este artículo, siempre que las mismas hayan cumplido las condiciones para ser consideradas como de reducida dimensión tanto en aquel período como en los 2 períodos impositivos anteriores a este último.

Lo establecido en el párrafo anterior será igualmente aplicable cuando dicha cifra de negocios se alcance como consecuencia de que se haya realizado una operación acogida al régimen fiscal establecido en el Capítulo VII del Título VII de esta Ley, siempre que las entidades que hayan realizado tal operación cumplan las condiciones para ser consideradas como de reducida dimensión tanto en el período impositivo en que se realice la operación como en los 2 períodos impositivos anteriores a este último.

El artículo no fija ningún tipo de gravamen: dice a qué entidades alcanza el capítulo de incentivos
y cómo se mide la cifra de negocios. De ahí salen dos datos del llamador. El primero es
`net_turnover_previous_period`, que llega ya elevado al año cuando el período impositivo anterior
duró menos de doce meses o la actividad se desarrolló durante un plazo inferior (apartado 2) y ya
referido al conjunto de entidades del grupo del artículo 42 del Código de Comercio cuando la
entidad forma parte de uno (apartado 3), con las eliminaciones e incorporaciones de la normativa
contable. El segundo es `entity_meets_article_101`, que llega ya depurado con el párrafo segundo del
apartado 1: la entidad patrimonial del artículo 5.2 no cumple el artículo. Ni la elevación al año ni
la agregación del grupo son cálculos de este módulo.

## 3. Disposición transitoria 44.ª. Especialidades por períodos impositivos

###### Disposición transitoria cuadragésima cuarta. Aplicación transitoria del tipo de gravamen general para microempresas y entidades de reducida dimensión.

### 3.1. Períodos impositivos que se inicien dentro del año 2026: la redacción aplicable

2\. Con efectos para los períodos impositivos que se inicien dentro del año 2026, a efectos de lo dispuesto en el artículo 29.1 de la LIS, se aplicarán las siguientes especialidades:

a) Las entidades cuyo importe neto de la cifra de negocios del período impositivo inmediato anterior sea inferior a 1 millón de euros, aplicarán la siguiente escala, salvo que deban tributar a un tipo diferente del general:

i) Por la parte de base imponible comprendida entre 0 y 50.000 euros, al tipo del 19 por ciento.

ii) Por la parte de base imponible restante, al tipo del 21 por ciento.

Cuando el período impositivo tenga una duración inferior al año, la parte de la base imponible que tributará al tipo del 19 por ciento será la resultante de aplicar a 50.000 euros la proporción en la que se hallen el número de días del período impositivo entre 365 días, o la base imponible del período impositivo cuando esta fuera inferior.

A estos efectos, el importe neto de la cifra de negocios se determinará con arreglo a lo dispuesto en los apartados 2 y 3 del artículo 101 de esta ley.

b) Las entidades que cumplan las previsiones previstas en el artículo 101 de esta ley tributarán al 23 %, salvo que deban tributar a un tipo diferente del general.

### 3.2. Períodos impositivos de 2025, 2027 y 2028: se citan y se excluyen

1\. Con efectos para los períodos impositivos que se inicien dentro del año 2025, a efectos de lo dispuesto en el artículo 29.1 de la LIS, se aplicarán las siguientes especialidades:

a) Las entidades cuyo importe neto de la cifra de negocios del período impositivo inmediato anterior sea inferior a 1 millón de euros, aplicarán la siguiente escala, salvo que deban tributar a un tipo diferente del general:

i) Por la parte de base imponible comprendida entre 0 y 50.000 euros, al tipo del 21 por ciento.

ii) Por la parte de base imponible restante, al tipo del 22 por ciento.

Cuando el período impositivo tenga una duración inferior al año, la parte de la base imponible que tributará al tipo del 21 por ciento será la resultante de aplicar a 50.000 euros la proporción en la que se hallen el número de días del período impositivo entre 365 días, o la base imponible del período impositivo cuando esta fuera inferior.

A estos efectos, el importe neto de la cifra de negocios se determinará con arreglo a lo dispuesto en los apartados 2 y 3 del artículo 101 de esta ley.

b) Las entidades que cumplan las previsiones previstas en el artículo 101 de esta ley tributarán al 24 %, salvo que deban tributar a un tipo diferente del general.

3\. Con efectos para los períodos impositivos que se inicien dentro del año 2027, a efectos de lo dispuesto en el artículo 29.1 de la LIS, las entidades que cumplan las previsiones previstas en el artículo 101 de esta ley tributarán al 22 %, salvo que deban tributar a un tipo diferente del general.

4\. Con efectos para los períodos impositivos que se inicien dentro del año 2028, a efectos de lo dispuesto en el artículo 29.1 de la LIS, las entidades que cumplan las previsiones previstas en el artículo 101 de esta ley tributarán al 21 %, salvo que deban tributar a un tipo diferente del general.

El apartado 2 es el que rige este módulo: sus cuantías —19 por ciento hasta el tramo de 50.000
euros, 21 por ciento por el resto y 23 por ciento para las entidades del artículo 101— son las que
sustituyen al 17, al 20 y al 20 por ciento del cuerpo del artículo 29.1. Los apartados 1, 3 y 4
quedan fuera porque sus efectos se agotan en períodos impositivos que empiezan fuera de 2026, y por
eso no se usa aquí el 24, el 22 ni el 21 por ciento que fijan. No hay instantánea histórica: el BOE
no ha sustituido el cuerpo del artículo, de modo que la redacción del fichero fijado en `2026/` es
la que el texto consolidado expresa (ADR 011 §1).

## 4. El `scope` `LisTaxRate`

Cada uno de los cuatro supuestos con tipo propio se resuelve encadenando `label` y `exception`, de
modo que la especialidad más específica sea excepción de la anterior; nunca como excepciones
hermanas y nunca con una condición negativa que silencie un conflicto (`AGENTS.md` §1.2). La cadena
va del tipo general al más específico —25 por ciento, 23 por ciento del art. 101, escala del 19 y el
21 por ciento y 15 por ciento de nueva creación—, así que el último gana cuando dos supuestos
concurren. El mapa de supuestos es:

| Supuesto | Tipo de gravamen | Precepto |
| :--- | :--- | :--- |
| Entidad patrimonial del art. 5.2 | 25 % general, sin escala | art. 29.1, párrafo último |
| Entidad de nueva creación, períodos ordinales 1 y 2 | 15 % | art. 29.1, párrafo séptimo |
| Cifra de negocios anterior inferior a 1 millón de euros | escala del 19 % y del 21 % | art. 29.1 y DT 44.ª.2.a) |
| Entidad que cumple el artículo 101 | 23 % | DT 44.ª.2.b) |
| Cualquier otra entidad | 25 % general | art. 29.1, párrafo primero |

```catala-metadata
declaration scope LisTaxRate:
  # Art. 29.1: tipo general, escala de las entidades con cifra de negocios inferior a 1 millón,
  # tipo de las entidades del art. 101 y tipo de las entidades de nueva creación. La DT 44.ª.2
  # fija las especialidades de los períodos impositivos que se inicien dentro de 2026.
  input net_turnover_previous_period content money
  input entity_meets_article_101 content boolean
  input entity_is_newly_created content boolean
  input positive_base_period_ordinal_as_new_entity content integer
  input entity_is_asset_holding_entity content boolean
  input tax_period_days content integer
  internal microenterprise_scale_first_limit content money
  internal microenterprise_scale_applies content boolean
  internal reduced_dimension_rate_applies content boolean
  internal new_creation_rate_applies content boolean
  output single_tax_rate content decimal
  output single_tax_rate_applies content boolean
  output applicable_scale content list of Fiscal_math.ScaleBracket
  output scale_applies content boolean
```

```catala
scope LisTaxRate:
  # Contrato de las entradas: lo que entrega el llamador y con qué cita.
  # -- net_turnover_previous_period: money. «Importe neto de la cifra de negocios del
  #    período impositivo inmediato anterior» del art. 29.1, determinado con las reglas
  #    de los apartados 2 y 3 del art. 101: elevado al año si el período duró menos y
  #    referido al conjunto de entidades del grupo del art. 42 del Código de Comercio
  #    cuando la entidad forme parte de uno.
  # -- entity_meets_article_101: boolean. Si la entidad «cumple las previsiones previstas
  #    en el artículo 101»: cifra de negocios inferior a 10 millones de euros y no
  #    patrimonial (art. 101.1 y su párrafo segundo).
  # -- entity_is_newly_created: boolean. Si la entidad es de nueva creación y realiza
  #    actividades económicas en el sentido del art. 29.1, párrafos octavo y noveno.
  # -- positive_base_period_ordinal_as_new_entity: integer. Ordinal del período
  #    impositivo contado desde el primero en que la base imponible resulta positiva:
  #    1 es ese primero, 2 el siguiente y 0 que todavía no hay ninguno.
  # -- entity_is_asset_holding_entity: boolean. Si la entidad tiene la consideración de
  #    patrimonial en los términos del art. 5.2.
  # -- tax_period_days: integer. Días del período impositivo (art. 27).

  # Art. 29.1, párrafo segundo, y DT 44.ª.2.a), párrafo segundo: «la parte de la base
  # imponible que tributará al tipo del 19 por ciento será la resultante de aplicar a
  # 50.000 euros la proporción en la que se hallen el número de días del período
  # impositivo entre 365 días». La proporción se compone en `decimal` —acotada a [0, 1]
  # (ADR 003 §3.e.2) y con el divisor 365 fijo en el texto, no un campo del llamador— y
  # se convierte a `money` una sola vez (ADR 003 §3.d). El otro término de la regla,
  # «o la base imponible … cuando esta fuera inferior», no se calcula aquí:
  # `Fiscal_math.ProgressiveScale` recorta cada tramo a la base que recibe, así que el
  # tramo del 19 por ciento nunca grava más que la base del período.
  definition microenterprise_scale_first_limit equals
    let clamped_tax_period_days equals
      if tax_period_days < 0 then 0
      else if tax_period_days > 365 then 365
      else tax_period_days
    in
    money of (50000.0 * ((decimal of clamped_tax_period_days) / 365.0))

  # Art. 29.1, párrafo primero, y DT 44.ª.2.a): la escala alcanza a «las entidades cuyo
  # importe neto de la cifra de negocios del período impositivo inmediato anterior sea
  # inferior a 1 millón de euros». El último párrafo del art. 29.1 la excluye para las
  # entidades patrimoniales del art. 5.2, exclusión que la DT 44.ª.2 hereda por su
  # remisión al art. 29.1. «Inferior» es estricto: el millón exacto ya no entra.
  definition microenterprise_scale_applies equals
    net_turnover_previous_period < $1,000,000.00
    and not (entity_is_asset_holding_entity)

  # Art. 29.1, párrafo sexto, y DT 44.ª.2.b): «Las entidades que cumplan las previsiones
  # previstas en el artículo 101». El hecho entra ya depurado por el llamador con el
  # art. 101.1, párrafo segundo, que aparta del artículo a la entidad patrimonial, así
  # que aquí no se vuelve a comprobar la patrimonialidad de esta rama.
  definition reduced_dimension_rate_applies equals entity_meets_article_101

  # Art. 29.1, párrafo séptimo: el 15 por ciento de las entidades de nueva creación rige
  # «en el primer período impositivo en que la base imponible resulte positiva y en el
  # siguiente», que son los ordinales 1 y 2. El último párrafo del art. 29.1 lo excluye
  # para las entidades patrimoniales del art. 5.2.
  definition new_creation_rate_applies equals
    entity_is_newly_created
    and positive_base_period_ordinal_as_new_entity >= 1
    and positive_base_period_ordinal_as_new_entity <= 2
    and not (entity_is_asset_holding_entity)

  # Art. 29.1, párrafo primero: «El tipo general de gravamen para los contribuyentes de
  # este Impuesto será el 25 por ciento». Es la regla general del apartado y el tipo al
  # que se vuelve cuando ninguna de sus especialidades alcanza a la entidad. El tipo va
  # como fracción en [0, 1] (ADR 003 §3.e.2).
  label single_tax_rate_general_art_29_1
  definition single_tax_rate equals 25%

  label single_tax_rate_applies_general_art_29_1
  definition single_tax_rate_applies equals true

  label applicable_scale_general_art_29_1
  definition applicable_scale equals []

  label scale_applies_general_art_29_1
  definition scale_applies equals false

  # DT 44.ª.2.b), en relación con el art. 29.1, párrafo sexto: las entidades que cumplen
  # el art. 101 tributan en 2026 al 23 por ciento.
  label single_tax_rate_art_101_dt_44_2_b
  exception single_tax_rate_general_art_29_1
  definition single_tax_rate
  under condition reduced_dimension_rate_applies
  consequence equals 23%

  label single_tax_rate_applies_art_101_dt_44_2_b
  exception single_tax_rate_applies_general_art_29_1
  definition single_tax_rate_applies
  under condition reduced_dimension_rate_applies
  consequence equals true

  label applicable_scale_art_101_dt_44_2_b
  exception applicable_scale_general_art_29_1
  definition applicable_scale
  under condition reduced_dimension_rate_applies
  consequence equals []

  label scale_applies_art_101_dt_44_2_b
  exception scale_applies_general_art_29_1
  definition scale_applies
  under condition reduced_dimension_rate_applies
  consequence equals false

  # DT 44.ª.2.a): las micropymes de la cifra de negocios aplican la escala del 19 y el 21
  # por ciento. Es excepción del 23 por ciento del art. 101 —el texto dice «salvo que
  # deban tributar a un tipo diferente del general»— y no su hermana, porque las dos
  # circunstancias pueden concurrir en la misma entidad y solo una puede regir. El tipo
  # único conserva el 25 por ciento general con su booleano en falso, para no inventar un
  # tipo que la ley no fija cuando rige la escala.
  label single_tax_rate_microenterprise_dt_44_2_a
  exception single_tax_rate_art_101_dt_44_2_b
  definition single_tax_rate
  under condition microenterprise_scale_applies
  consequence equals 25%

  label single_tax_rate_applies_microenterprise_dt_44_2_a
  exception single_tax_rate_applies_art_101_dt_44_2_b
  definition single_tax_rate_applies
  under condition microenterprise_scale_applies
  consequence equals false

  # DT 44.ª.2.a) i) y ii): «entre 0 y 50.000 euros, al tipo del 19 por ciento» y «la parte
  # de base imponible restante, al tipo del 21 por ciento». El límite de 50.000 euros es
  # del tramo inferior —el superior queda abierto, como en toda escala del BOE (ADR 003
  # §1.2)— y se prorratea por los días del período impositivo.
  label applicable_scale_microenterprise_dt_44_2_a
  exception applicable_scale_art_101_dt_44_2_b
  definition applicable_scale
  under condition microenterprise_scale_applies
  consequence equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content microenterprise_scale_first_limit -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: microenterprise_scale_first_limit -- bracket_width: Absent -- applicable_rate: 21% }
  ]

  label scale_applies_microenterprise_dt_44_2_a
  exception scale_applies_art_101_dt_44_2_b
  definition scale_applies
  under condition microenterprise_scale_applies
  consequence equals true

  # Art. 29.1, párrafo séptimo: el 15 por ciento de las entidades de nueva creación es
  # excepción de la escala, porque el precepto lo reserva para cuando la entidad no deba
  # tributar a un tipo inferior («excepto si … deban tributar a un tipo inferior») y el 15
  # por ciento lo es frente al 19, al 21 y al 23 por ciento de 2026.
  label single_tax_rate_new_creation_art_29_1
  exception single_tax_rate_microenterprise_dt_44_2_a
  definition single_tax_rate
  under condition new_creation_rate_applies
  consequence equals 15%

  label single_tax_rate_applies_new_creation_art_29_1
  exception single_tax_rate_applies_microenterprise_dt_44_2_a
  definition single_tax_rate_applies
  under condition new_creation_rate_applies
  consequence equals true

  label applicable_scale_new_creation_art_29_1
  exception applicable_scale_microenterprise_dt_44_2_a
  definition applicable_scale
  under condition new_creation_rate_applies
  consequence equals []

  label scale_applies_new_creation_art_29_1
  exception scale_applies_microenterprise_dt_44_2_a
  definition scale_applies
  under condition new_creation_rate_applies
  consequence equals false
```

## 5. Decisiones de modelado

1. **Redacción aplicable.** Se transcribe el artículo 29.1 con las especialidades de la disposición
   transitoria 44.ª.2, que son las de los períodos impositivos iniciados dentro de 2026, y se
   excluyen citándolas las de los apartados 1, 3 y 4 de la misma disposición. El apartado 2 no
   crea una segunda tabla: desplaza las cuantías del cuerpo del artículo, y eso es lo que hace la
   escala publicada (ADR 011 §1).

2. **El tipo viaja como fracción en `[0, 1]`.** `single_tax_rate` publica `0.25`, `0.23` y `0.15`,
   no los porcentajes de la escala 0 a 100, porque es la unidad con la que el proyecto representa
   cualquier tipo (ADR 003 §3.e.2). El precepto no manda expresar estos tipos con un número fijo de
   decimales, así que no se redondean: son los literales del texto.

3. **El tipo único y la escala son excluyentes, y los booleanos lo dicen.** Cuando rige la escala,
   `scale_applies` vale cierto y `single_tax_rate_applies` vale falso. `single_tax_rate` conserva
   entonces el 25 por ciento general, que es el tipo del apartado 29.1 del que cuelgan las
   especialidades, y **no** se inventa un 0 por ciento para un caso en el que la ley no fija ningún
   tipo único. Quien consuma el módulo tiene que mirar el booleano antes de usar el tipo.

4. **Redondeo único del tramo prorrateado.** El límite del tramo del 19 por ciento es un único
   producto y una única división, los dos en `decimal`, seguidos de una sola conversión a `money`:
   nunca se multiplica ni se divide sobre un importe ya redondeado (ADR 003 §3.d). El 365 del
   divisor es una constante del texto y no un campo del llamador, así que no hay divisor que
   blindar con `Integer.max`.

5. **La proporción de días se acota a `[0, 1]`.** El precepto solo describe períodos impositivos de
   duración inferior al año, pero `tax_period_days` es un entero del llamador: un período de 366
   días o más daría una proporción superior a la unidad y un tramo del 19 por ciento mayor que los
   50.000 euros del texto, y un número de días negativo daría un límite negativo. La proporción se
   acota a `[0, 1]` antes de multiplicarla (ADR 003 §3.e.2), de modo que un período anual completo
   —365 o 366 días— rinde siempre el tramo entero de 50.000 euros.

6. **«O la base imponible del período impositivo cuando esta fuera inferior».** El contrato
   congelado no recibe la base imponible: publica la escala, no la cuota. El segundo término de la
   regla no se pierde por ello, porque `Fiscal_math.ProgressiveScale` recorta cada tramo a la base
   que recibe y el tramo del 19 por ciento nunca grava una base mayor que la del período.

7. **Entidad patrimonial.** El último párrafo del artículo 29.1 aparta del 20, del 17 y del 15 por
   ciento —y, por la remisión de la disposición transitoria 44.ª.2, también del 19, del 21 y del 23
   por ciento— a la entidad patrimonial del artículo 5.2. La exclusión entra como condición de las
   dos especialidades que el módulo calcula, no como una negación sobre el resultado de otra regla.
   La rama del artículo 101 no la repite: `entity_meets_article_101` llega ya depurada por el
   llamador con el párrafo segundo del artículo 101.1, que es la misma exclusión.

8. **El 15 por ciento gana a la escala y al 23 por ciento.** El párrafo séptimo del artículo 29.1
   reserva el tipo de las entidades de nueva creación para cuando la entidad no deba tributar a un
   tipo inferior, y en 2026 el 15 por ciento lo es frente al 19, al 21 y al 23. Por eso su excepción
   es la última de la cadena y prevalece sobre las otras dos.

9. **Hechos del llamador.** Las causas que impiden entender iniciada la actividad económica del
   párrafo octavo (actividad previa de entidades vinculadas del artículo 18 o de una persona física
   con participación superior al 50 por ciento) y la exclusión del párrafo noveno (pertenencia a un
   grupo del artículo 42 del Código de Comercio) viajan dentro de `entity_is_newly_created`: no se
   reconstruyen, porque sus hechos no están en el texto fijado (ADR 003 §4.2 y §4.4).

10. **Fuera de alcance.** La cuota íntegra —aplicar la escala a una base— es del módulo que la
    calcula con `Fiscal_math.ProgressiveScale`; la tributación de las cooperativas (apartado 2), de
    las entidades de la Ley 49/2002 (apartado 3) y de las instituciones de inversión colectiva
    (apartado 4) quedan transcritas arriba y fuera del `scope` (ADR 011 §1); y la regularización de
    los tipos por la Inspección no es un cálculo de este módulo.
