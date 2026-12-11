> Module Canarias_cultural_and_nonprofit_donations
> Using Fiscal_types

# Decreto Legislativo 1/2009 (Canarias) — Artículos 4 bis y 4 ter. Donaciones para fines culturales, deportivos, investigación o docencia y donaciones a entidades sin ánimo de lucro

Dos deducciones de la cuota íntegra autonómica canaria por donativos. El art. 4 bis da un 15 por
100 de las donaciones y aportaciones descritas en sus seis letras, cada una con su propia base
máxima por período impositivo y contribuyente (50.000 euros en a), d), e) y f); 3.000 euros en b) y
c)), y cierra el conjunto con un límite del 5 por 100 de la cuota íntegra autonómica. El art. 4 ter
añade a la deducción estatal del art. 68.3 LIRPF una escala propia por entidad beneficiaria —20 por
100 hasta 150 euros y 15 por 100 del resto, con el 17,5 por 100 del exceso de 150 euros de la entidad
en la que se reitera la donación—, con la base de la deducción acotada al 10 por 100 de la base
liquidable del contribuyente. El art. 5 fija los requisitos de certificación de las dos deducciones y
no tiene magnitud que calcular.

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (norma
`CCAA_CANARIAS` del `sources/MANIFEST.json`, `BOC-j-2009-90008`, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`, SHA-256
`b71d656a2249fa546705f1b0e20709211922f93bef955e91dd2bcbbc985d4d05`, líneas 158 a 186, 188 a 205 y
207 a 217).

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **Las seis bases máximas del art. 4 bis son topes de la base, no de la deducción.** El texto
   repite «La base máxima de deducción, a estos efectos, será de [...] euros por periodo
   impositivo», de modo que la deducción es el 15 por 100 de cada base ya acotada: una donación de
   60.000,00 euros a la Administración pública canaria deja la base en 50.000,00 y la deducción en
   7.500,00, no en 9.000,00. La misma lectura que el art. 110-12 del texto aragonés
   (`Aragon_dacion_en_pago_rent_deduction`).
2. **El límite del 5 por 100 es uno solo para todo el artículo y opera sobre la deducción.** La
   cabecera del art. 4 bis lo enuncia antes de las letras —«podrán deducir el 15 por 100, con el
   límite del 5 por 100 de la cuota íntegra autonómica»—, así que no hay un 5 por 100 por letra ni
   un reparto del exceso entre letras: la deducción del artículo es `min(15 % × bases acotadas,
   5 % × cuota íntegra autonómica)`. En tributación conjunta el 5 por 100 se calcula sobre la cuota
   conjunta resultante, como advierte el comentario del campo en la `catala-metadata` congelada.
3. **La escala del art. 4 ter.1 se aplica por entidad, no sobre una bolsa única del contribuyente.**
   El párrafo primero habla de «la base de la deducción en favor de esa misma entidad» y el segundo
   del «porcentaje [...] en favor de esa misma entidad que exceda de 150 euros», así que el tramo del
   20 por 100 y el del 17,5 por 100 son de cada entidad: la entrada es una lista con un elemento por
   entidad beneficiaria y no un importe agregado con un contador, que confundiría dos entidades de
   150,00 euros cada una con una sola de 300,00.
4. **El límite de los 150 euros es del tramo inferior (ADR 003 §1.2).** «Base de deducción importe
   hasta 150 euros» cierra en 150,00 euros incluidos y «que exceda de 150 euros» empieza por encima
   (ADR 003 §1.1): con una base de 150,00 euros íntegros, los 150,00 llevan el 20 por 100 y no queda
   resto.
5. **La base liquidable del art. 4 ter.2 es la suma de la general y de la del ahorro (ADR 006 §5).**
   `contributor_taxable_base` suma las bases de los arts. 50 y 51 LIRPF, que llegan como
   `general_taxable_base` y `savings_taxable_base`; es la misma lectura que el art. 69.1 LIRPF en
   `State_deductions.DonationsDeduction`. El 10 por 100 se acota en `$0` porque una base liquidable
   negativa (arts. 48.a y 50.3 LIRPF) no habilita deducción alguna.
6. **Cuando el 10 por 100 recorta la base, el exceso se reparte en proporción a la base de cada
   entidad.** El texto no privilegia ninguna entidad al repartir el exceso y las entidades pueden
   llevar tipos distintos (15 por 100 y 17,5 por 100), así que se reduce el importe de todas en la
   misma proporción con `base_scale_factor` en `decimal`, acotado en `[0, 1]` (ADR 003 §3.e.2): es
   la misma solución que el art. 69.1 aplica en `State_deductions.DonationsDeduction`.
7. **Un solo redondeo por resultado legal (ADR 003 §3.d.1).** En el art. 4 bis el 15 por 100 se
   compone en `decimal` sobre la suma de las bases acotadas —que son céntimos exactos, porque son
   sumas y `Money.min`/`Money.max`— y se convierte a `money` una sola vez al aplicar el límite del
   5 por 100. En el art. 4 ter la escala entera —el 20 por 100 del tramo bajo, el 15 por 100 o el
   17,5 por 100 del resto y el prorrateo del exceso— se arrastra en `decimal` sobre todas las
   entidades y se convierte a `money` una sola vez en la salida.
8. **Suelo en `$0` (ADR 003 §4.1).** Toda deducción en cuota es una minoración y su importe nunca es
   negativo: cada base de entrada se acota en `$0` por separado y la salida vuelve a acotarse, de modo
   que un donativo negativo de una entidad ni resta de las demás ni deja la salida por debajo de
   cero.
9. **Ni el art. 4 ter.3 ni el art. 5 añaden magnitudes.** La incompatibilidad con los arts. 3 y 4 bis
   sobre las mismas cantidades aportadas a los mismos beneficiarios la resuelve el llamador (ADR 004
   §2), y los requisitos de certificación del art. 5 —certificación de la entidad donataria,
   identificación del proyecto y carácter irrevocable de la donación— son hechos acreditados que la
   `catala-metadata` congelada no recibe (ADR 003 §4.4): el módulo no los reconstruye ni los
   enmascara.
10. **La base de la deducción de la Ley 49/2002 no está en `sources/` y entra como dato del
    llamador.** El art. 4 ter.2 remite a esa ley para definir la base; el módulo recibe el importe del
    donativo a cada entidad ya con derecho a deducción (ADR 003 §4.2). Lo que sí es texto fijado —la
    escala de tipos y el límite del 10 por 100— es lo que se modela aquí.

## Artículo 4 bis. Deducción por donaciones y aportaciones para fines culturales, deportivos, investigación o docencia.

Los contribuyentes podrán deducir el 15 por 100, con el límite del 5 por 100 de la cuota íntegra autonómica, de las donaciones y aportaciones efectuadas para los destinatarios y finalidades que se indican a continuación:

a) Las donaciones dinerarias efectuadas a la Administración pública de la Comunidad Autónoma de Canarias, corporaciones locales canarias y a las entidades públicas de carácter cultural, deportivo o de investigación que dependan de las mismas, siempre que se destinen a la financiación de programas de gasto o actuaciones que tengan por objeto la promoción de cualquier actividad cultural, deportiva o de investigación distinta de las descritas en los artículos 3 y 4.

La base máxima de deducción, a estos efectos, será de 50.000 euros por periodo impositivo.

b) Las donaciones dinerarias efectuadas a empresas culturales con fondos propios inferiores a 300.000 euros, cuya actividad sea la cinematografía, las artes escénicas, la música, la pintura y otras artes visuales o audiovisuales o la edición, siempre que se destinen al desarrollo de su actividad.

La base máxima de deducción, a estos efectos, será de 3.000 euros por periodo impositivo.

c) Las donaciones dinerarias efectuadas a empresas científicas con fondos propios inferiores a 300.000 euros, cuya actividad principal sea la investigación, siempre que se destinen al desarrollo de su actividad.

La base máxima de deducción, a estos efectos, será de 3.000 euros por periodo impositivo.

d) Las donaciones dinerarias efectuadas a las universidades públicas y privadas, a los centros de investigación y a los centros superiores de enseñanzas artísticas de la Comunidad Autónoma de Canarias, cuando se destinen a la financiación de programas de gasto o actuaciones que tengan por objeto actividades de investigación o docencia.

La base máxima de deducción, a estos efectos, será de 50.000 euros por periodo impositivo.

e) Las donaciones dinerarias efectuadas a las universidades públicas de la Comunidad Autónoma de Canarias y a los centros públicos de enseñanzas artísticas superiores de la citada comunidad con destino a la financiación de programas de gasto o actuaciones para el fomento del acceso a la educación superior.

La base máxima de deducción, a estos efectos, será de 50.000 euros por periodo impositivo.

f) Las aportaciones de capital efectuadas a empresas de base tecnológica creadas o desarrolladas a partir de patentes o de resultados generados por proyectos de investigación realizados en universidades canarias.

La base máxima de la deducción, a estos efectos, será de 50.000 euros por periodo impositivo.

## Artículo 4 ter. Deducción por donaciones a entidades sin ánimo de lucro.

1\. Los contribuyentes podrán aplicar en la cuota autonómica una deducción adicional a la prevista en el artículo 68.3 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, por los donativos, donaciones y aportaciones a las entidades a quienes se refiere la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, de acuerdo con la siguiente escala:

| Base de deducción importe hasta | Porcentaje de deducción |
| --- | --- |
| 150 euros. | 20 |
| Resto base de deducción. | 15 |

Si en los dos periodos impositivos inmediatos anteriores se hubieran realizado donativos, donaciones o aportaciones con derecho a deducción en favor de una misma entidad por importe igual o superior, en cada uno de ellos, al del ejercicio anterior, el porcentaje de deducción aplicable a la base de la deducción en favor de esa misma entidad que exceda de 150 euros será el 17,5%.

2\. La base de la deducción a la que se refiere este artículo no podrá exceder del 10% de la base liquidable del contribuyente. La base de la deducción será la definida en la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo.

3\. La deducción a la que se refiere el presente artículo será incompatible con las previstas en los artículos 3 y 4 bis de esta ley cuando la misma se aplique sobre las cantidades aportadas a los mismos beneficiarios perceptores de los donativos, donaciones y aportaciones que originan la aplicación de aquella.

## Artículo 5. Requisitos para la aplicación de las deducciones anteriores.

La aplicación por el contribuyente de las deducciones previstas en los artículos 3, 4 y 4-bis de este texto refundido exigirá el cumplimiento de los requisitos siguientes:

a) Obtener de la entidad donataria certificación en la que figure, además del número de identificación fiscal y de los datos de identificación personal del donante y de la entidad donataria, fecha y destino del donativo, y su importe, cuando este sea dinerario. Tratándose de donaciones no dinerarias, deberá acreditarse el valor de los bienes donados, mediante certificación expedida por la empresa de base tecnológica beneficiaria, así como los datos identificativos del documento público u otro documento auténtico acreditativo de la entrega del bien o derecho donado.

b) En el caso de la deducción regulada en el artículo 4-bis, cuando el destinatario de la donación sea una entidad o universidad canaria de naturaleza pública, en la certificación expedida a la que se refiere la letra anterior se le incorporará la identificación del proyecto de interés cultural, deportivo investigación o docente. Cuando el donatario tenga naturaleza privada, deberá constar una certificación adicional, expedida por la consejería competente, en la que se haga constar que el citado proyecto es de interés cultural, deportivo de investigación o docente.

c) Constar en la certificación señalada en la letra a) anterior la mención expresa de que la donación se haya efectuado de manera irrevocable y de que la misma se ha aceptado. La revocación de la donación determinará la obligación de ingresar las cuotas correspondientes a los beneficios disfrutados en el periodo impositivo del ejercicio en el que dicha revocación se produzca, sin perjuicio de los intereses de demora que procedan.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/canarias.json`, ticket
`W2-CA-05`, huella `e05b206b8eff43f037452050adeff61c319d89217151a5154ccc1ff5c0e62dd9`) se pega
completa y sin cambios. Los dos `scope` calculan así:

- `CanariasCulturalDonationsDeduction`: `limited_donation_bases` son las seis letras del art. 4 bis
  con su tope propio y su suelo en `$0`; `cultural_deduction_before_limit` es el 15 por 100 de su
  suma, en `decimal`; `quota_limit` es el 5 por 100 de la cuota íntegra autonómica; la salida es la
  menor de las dos, acotada en `$0`.
- `CanariasNonProfitDonationsDeduction`: `recipient_base_sum` es la suma de las bases de las
  entidades, `contributor_taxable_base` la base liquidable del contribuyente (general + ahorro),
  `deduction_base_limit` su 10 por 100, `base_scale_factor` la fracción con la que se acota el exceso
  y `donations_deduction_before_limit` la escala entera en `decimal`, que la salida convierte a
  `money` una sola vez.

No hay `label`/`exception` en este módulo: ninguna de las dos deducciones tiene un supuesto de
exclusión que concurra con otro sobre la misma salida. La incompatibilidad del art. 4 ter.3 es entre
deducciones de módulos distintos y la resuelve el llamador (decisión 9), no una condición negativa
sobre esta salida (AGENTS.md §1.2).

```catala-metadata
declaration structure CanariasDonationRecipient:
  # Art. 4 ter.2: «La base de la deducción será la definida en la Ley 49/2002», es decir el
  # importe del donativo a esa entidad; la escala del apartado 1 se aplica «a la base de la
  # deducción en favor de esa misma entidad».
  data deduction_base content money
  # Art. 4 ter.1, párrafo segundo: «Si en los dos periodos impositivos inmediatos anteriores
  # se hubieran realizado donativos, donaciones o aportaciones con derecho a deducción en
  # favor de una misma entidad por importe igual o superior, en cada uno de ellos, al del
  # ejercicio anterior».
  data repeated_donation_to_same_entity content boolean

declaration scope CanariasCulturalDonationsDeduction:
  # Art. 4 bis: el 15 por 100 de las donaciones y aportaciones de cada letra, cada una con
  # su propia base máxima por período impositivo y contribuyente: 50.000 euros en a), d),
  # e) y f) y 3.000 euros en b) y c).
  input public_administration_donation_base content money
  input cultural_company_donation_base content money
  input scientific_company_donation_base content money
  input university_or_research_donation_base content money
  input higher_education_access_donation_base content money
  input technology_based_capital_contribution_base content money
  # Art. 4 bis, último párrafo: el importe no puede exceder del 5 % de la cuota íntegra
  # autonómica, calculado sobre la cuota resultante de la tributación conjunta.
  input regional_gross_tax content money
  internal limited_donation_bases content list of money
  internal cultural_deduction_before_limit content decimal
  internal quota_limit content money
  output cultural_donations_deduction content money

declaration scope CanariasNonProfitDonationsDeduction:
  # Art. 4 ter.1: escala del 20 % hasta 150 euros y del 15 % del resto de la base de cada
  # entidad, con el 17,5 % para el exceso de 150 euros de la entidad en la que se reitera
  # la donación.
  input donation_recipients content list of CanariasDonationRecipient
  # Art. 4 ter.2: «La base de la deducción a la que se refiere este artículo no podrá
  # exceder del 10% de la base liquidable del contribuyente», que es la suma de la base
  # liquidable general y de la del ahorro (arts. 50 y 51 LIRPF, ADR 006 §5).
  input general_taxable_base content money
  input savings_taxable_base content money
  internal recipient_base_sum content money
  internal contributor_taxable_base content money
  internal deduction_base_limit content money
  internal base_scale_factor content decimal
  internal donations_deduction_before_limit content decimal
  output non_profit_donations_deduction content money
```

```catala
scope CanariasCulturalDonationsDeduction:
  # Art. 4 bis: «podrán deducir el 15 por 100 [...] con el límite del 5 por 100 de la cuota
  # íntegra autonómica, de las donaciones y aportaciones efectuadas para los destinatarios y
  # finalidades que se indican a continuación». Cada letra tiene su propia base máxima «por
  # periodo impositivo» y el tope es de la base, no de la deducción (decisión 1): a), d), e) y
  # f) 50.000 euros; b) y c) 3.000 euros. `Money.min`/`Money.max` solo comparan céntimos, así
  # que la lista resultante es exacta y no introduce ningún redondeo (ADR 003 §3.b). El suelo
  # en `$0` de cada base es la regla de las deducciones en cuota (ADR 003 §4.1).
  definition limited_donation_bases equals
    [ Money.max of $0, (Money.min of public_administration_donation_base, $50,000.00);
      Money.max of $0, (Money.min of cultural_company_donation_base, $3,000.00);
      Money.max of $0, (Money.min of scientific_company_donation_base, $3,000.00);
      Money.max of $0, (Money.min of university_or_research_donation_base, $50,000.00);
      Money.max of $0, (Money.min of higher_education_access_donation_base, $50,000.00);
      Money.max of $0,
        (Money.min of technology_based_capital_contribution_base, $50,000.00) ]

  # Art. 4 bis: «el 15 por 100». El producto se arrastra en `decimal` sobre la suma de las
  # bases ya acotadas y se convierte a `money` una sola vez, al aplicarle el límite del 5 por
  # 100 (ADR 003 §3.d.1). La suma es de importes exactos, no vuelve a redondear.
  definition cultural_deduction_before_limit equals
    15% * (decimal of (Money.sum of limited_donation_bases))

  # Art. 4 bis: «con el límite del 5 por 100 de la cuota íntegra autonómica». Es un importe
  # legal y por eso vive en `money` (ADR 003 §3.b); se acota en `$0` porque una cuota íntegra
  # negativa no habilita deducción alguna (ADR 003 §4.1).
  definition quota_limit equals
    Money.max of $0, ($1.00 * (5% * (decimal of regional_gross_tax)))

  # Art. 4 bis: la deducción del artículo es el 15 por 100 de las seis bases acotadas, sin
  # pasar del 5 por 100 de la cuota íntegra autonómica. «Con el límite del 5 por 100» deja
  # pasar el valor exacto del límite (ADR 003 §1.1), que es lo que hace `Money.min`, y el
  # conjunto se acota en `$0` porque una deducción en cuota nunca es negativa (ADR 003 §4.1).
  definition cultural_donations_deduction equals
    Money.max of $0,
      (Money.min of quota_limit, ($1.00 * cultural_deduction_before_limit))

scope CanariasNonProfitDonationsDeduction:
  # Art. 4 ter.2: «la base liquidable del contribuyente» es la suma de la base liquidable
  # general y de la del ahorro (arts. 50 y 51 LIRPF, ADR 006 §5). La suma de importes en
  # `money` es exacta y conserva el signo de las dos bases (ADR 003 §4.1).
  definition contributor_taxable_base equals
    general_taxable_base + savings_taxable_base

  # Art. 4 ter.1: la escala se aplica «a la base de la deducción en favor de esa misma
  # entidad», así que la suma recorre las entidades y no una bolsa única (decisión 3). Cada
  # base se acota en `$0` por separado: un donativo negativo de una entidad no resta de las
  # demás (ADR 003 §4.1).
  definition recipient_base_sum equals
    Money.sum of (map each recipient among donation_recipients to
      Money.max of $0, (recipient.deduction_base))

  # Art. 4 ter.2: «La base de la deducción a la que se refiere este artículo no podrá exceder
  # del 10% de la base liquidable del contribuyente». El límite es un importe legal y se
  # acota en `$0` porque una base liquidable negativa (arts. 48.a y 50.3 LIRPF) no habilita
  # deducción alguna (ADR 003 §4.1 y ADR 006 §5).
  definition deduction_base_limit equals
    Money.max of $0, ($1.00 * (10% * (decimal of contributor_taxable_base)))

  # Art. 4 ter.2 y ADR 006 §5: si el 10 por 100 recorta la base, el exceso se reparte entre
  # entidades en proporción a la base de cada una, porque el texto no privilegia ninguna y
  # llevan tipos distintos (decisión 6). Es la misma fracción que el art. 69.1 LIRPF aplica
  # en `State_deductions.DonationsDeduction`. Se acota en `[0, 1]` (ADR 003 §3.e.2) y no se
  # redondea. Sin base que repartir —lista vacía o todas las entidades en `$0`— la fracción
  # no existe y vale `1.0`: el techo del 10 por 100 no recorta una base nula (ADR 003
  # §3.e.4: el divisor se acota con `Integer.max of (n, 1)` o, aquí, con la rama explícita
  # del cero).
  definition base_scale_factor equals
    if recipient_base_sum = $0 then 1.0
    else
      Decimal.min of 1.0,
        (Decimal.max of 0.0,
          ((decimal of deduction_base_limit) / (decimal of recipient_base_sum)))

  # Art. 4 ter.1: «de acuerdo con la siguiente escala: [hasta 150 euros, el 20 por 100] [resto
  # base de deducción, el 15 por 100]», con el 17,5 por 100 del «exceso de 150 euros» de la
  # entidad en la que se reitera la donación. El límite de 150 euros pertenece al tramo
  # inferior y «exceda de 150» empieza por encima (ADR 003 §1.1 y §1.2): una base de 150,00
  # euros lleva el 20 por 100 entero. La escala, el prorrateo del exceso y el tipo de cada
  # tramo se componen en `decimal` sobre todas las entidades y la salida convierte a `money`
  # una sola vez, que es el único redondeo del resultado legal (ADR 003 §3.d.1).
  definition donations_deduction_before_limit equals
    Decimal.sum of (map each recipient among donation_recipients to
      let recipient_base equals Money.max of $0, (recipient.deduction_base) in
      let scaled_base equals (decimal of recipient_base) * base_scale_factor in
      let lower_band_base equals Decimal.min of scaled_base, (decimal of $150.00) in
      (lower_band_base * 20%)
      + ((scaled_base - lower_band_base)
         * (if recipient.repeated_donation_to_same_entity then 17.5% else 15%)))

  # Art. 4 ter.1 y 2: la deducción es la escala del apartado 1 sobre las bases acotadas por
  # el 10 por 100 del apartado 2. `Decimal.sum` de una lista vacía es cero, así que no hace
  # falta una regla aparte para la lista vacía, y la salida se acota en `$0` porque una
  # deducción en cuota nunca es una minoración negativa (ADR 003 §4.1). Es la conversión
  # única a `money` de toda la cadena (ADR 003 §3.d.1).
  definition non_profit_donations_deduction equals
    Money.max of $0, ($1.00 * donations_deduction_before_limit)
```
