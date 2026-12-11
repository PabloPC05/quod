> Module Valencia_business_investment_deduction
> Using Fiscal_types

# Ley 13/1997 (Comunitat Valenciana) — Artículo 4.Uno.z). Deducción por inversión en acciones o participaciones de entidades nuevas

Deducción de la cuota íntegra autonómica valenciana por las cantidades invertidas en el ejercicio en
la suscripción y desembolso de acciones o participaciones sociales como consecuencia de acuerdos de
constitución o de ampliación de capital de sociedades anónimas, de responsabilidad limitada y
sociedades laborales, o de las aportaciones a sociedades cooperativas. El número 1 fija el 30 % de la
inversión con un límite de 6.600 euros; el número 2 añade un incremento del 15 % con un límite propio
de 15.000 euros cuando concurre alguna de las condiciones de sus tres guiones; y el número 3 remite al
llamador el arrastre de la deducción no aplicada por insuficiencia de cuota.

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`, líneas 638 a 668, bloque `inversion_entidades` del
ticket).

## Artículo 4.Uno.z) — inversión en acciones o participaciones de entidades nuevas

z) 1. Los contribuyentes podrán deducir en la cuota íntegra autonómica, y con límite de 6.600 euros, el 30 % de las cantidades invertidas durante el ejercicio en la suscripción y desembolso de acciones o participaciones sociales como consecuencia de acuerdos de constitución o de ampliación de capital de sociedades anónimas, de responsabilidad limitada y sociedades laborales o de aportaciones voluntarias u obligatorias efectuadas por los socios a las sociedades cooperativas, siempre que se cumplan los siguientes requisitos:

a) No ha de tratarse de acciones o participaciones en una entidad a través de la cual se ejerza la misma actividad que se venía ejerciendo anteriormente mediante otra titularidad.

b) La entidad en la cual hay que materializar la inversión tiene que cumplir los siguientes requisitos:

1\. Tener el domicilio social y fiscal en la Comunitat Valenciana y mantenerlo durante los tres años siguientes a la constitución o ampliación.

2\. Ejercer una actividad económica durante los tres años siguientes a la constitución o ampliación. A tal efecto, no ha de tener por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo dispuesto en el artículo 4.8.º Dos.a de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio.

3\. Tiene que contar, como mínimo, con una persona ocupada con contrato laboral y a jornada completa, dada de alta en el régimen general de la Seguridad Social durante los tres años siguientes a la constitución o ampliación.

4\. En caso de que la inversión se hubiera realizado mediante una ampliación de capital o de nuevas aportaciones, la sociedad debe haber sido constituida en los cinco años anteriores a la fecha de esta ampliación, o en los siete años siguientes a dicha constitución en el caso de las empresas emergentes de biotecnología, energía, industriales y otros sectores estratégicos o que hayan desarrollado tecnología propia, diseñada íntegramente en España, a las que se refiere el apartado 1 del artículo 3 de la Ley 28/2022, de 21 de diciembre, de fomento del ecosistema de las empresas emergentes, siempre que, además, durante los veinticuatro meses siguientes a la fecha del inicio del periodo impositivo del impuesto sobre sociedades en que se hubiera realizado la inversión, su plantilla media se incremente, al menos, en una persona respecto a la plantilla media existente los doce meses anteriores y que este incremento se mantuviera durante un periodo adicional otros veinticuatro meses.

Para el cálculo de la plantilla media total de la empresa y de su incremento, se tomarán las personas empleadas, en los términos en que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación con la jornada completa.

Los requisitos contenidos en los números 3 y 4 no serán exigibles para las sociedades laborales ni para las sociedades cooperativas de trabajo asociado.

c) Las operaciones en que sea aplicable la deducción tienen que formalizarse en escritura pública, en la cual tiene que especificarse la identidad de los inversores y el importe de la inversión respectiva. No obstante, en el caso de las sociedades cooperativas y excepto en los supuestos de constitución, no será necesaria la formalización en escritura pública, debiéndose justificar la suscripción y desembolso de las aportaciones obligatorias o voluntarias al capital social realizadas por las personas socias mediante una certificación firmada por quien ostente la secretaría de la cooperativa, con el visto bueno de la presidencia de la misma y con las firmas legitimadas notarialmente. No será necesaria la legitimación en el caso de que la certificación sea firmada digitalmente mediante un servicio de confianza cualificado de los previstos en el Reglamento (UE) 910/2014 del Parlamento Europeo y del Consejo, de 23 de julio de 2014, relativo a la identificación electrónica y los servicios de confianza para las transacciones electrónicas en el mercado interior. Cuando se hayan efectuado por la misma persona socia varias suscripciones o desembolsos durante el ejercicio, será suficiente con que se expida una única certificación, en la que consten todas las fechas de suscripción y desembolso.

d) Las participaciones adquiridas tienen que mantenerse en el patrimonio del contribuyente durante un periodo mínimo de los tres años siguientes a la constitución o ampliación.

2\. La deducción regulada en el número 1 podrá incrementarse en un 15 % adicional, con límite de 15.000 euros, cuando, además de cumplir los requisitos anteriores, las entidades receptoras de fondos cumplan alguna de las siguientes condiciones:

– Acrediten ser pequeñas y medianas empresas innovadoras a los efectos del Real decreto 475/2014, de 13 de junio, sobre bonificaciones en la cotización a la Seguridad Social del personal investigador, o estén participadas por universidades u organismos de investigación.

– Tengan su domicilio fiscal en algún municipio en riesgo de despoblamiento.

– Sean calificados como Empresas Emergentes de la Comunitat Valenciana.

3\. En el supuesto de que el contribuyente carezca de cuota íntegra autonómica suficiente para aplicarse la totalidad o parte de la presente deducción en el periodo en que se genere el derecho a su aplicación, el importe no deducido podrá aplicarse en los tres períodos impositivos siguientes hasta agotar, en su caso, su importe total.

## Decisiones de modelado

1. **El 30 % del número 1 y el 15 % adicional del número 2 tienen su propio tope.** «El 30 % de las
   cantidades invertidas [...] con límite de 6.600 euros» y «podrá incrementarse en un 15 % adicional,
   con límite de 15.000 euros» no comparten límite: el tope de 15.000 euros es independiente del de
   6.600 y cada porcentaje se acota por separado. La deducción es la suma de los dos sumandos ya
   acotados.
2. **Dos sumandos porcentuales topados en `decimal` y una sola conversión a `money` (ADR 004 §10 y
   ADR 003 §3.d.1).** El número 1 y el número 2 describen dos productos porcentuales topados sobre la
   misma base —el 30 % acotado a 6.600 y el 15 % acotado a 15.000—, no dos importes que el precepto
   nombre por sí mismos (ADR 003 §3.c.2). Por eso cada sumando se compone en `decimal` (con el tope
   aplicado con `Decimal.min`), se suman los dos y la suma se convierte a `money` una única vez:
   redondear cada sumando se aparta de la cifra legal (con 21.999,92 euros la cadena exacta da
   9.899,964 → 9.899,96, y los sumandos redondeados darían 9.899,97). Así lo recongeló el Planner en
   la `catala-metadata` de este ticket, que declara `base_deduction` y `additional_deduction` como
   `internal` de tipo `decimal`. No hay ningún producto ni división encadenado sobre `money`.
3. **El suelo en cero es de toda deducción en cuota y también de la base (ADR 003 §4.1).** Una
   inversión o una subvención negativa es un dato fuera de dominio del llamador y no puede producir
   una deducción negativa: `deductible_investment` se acota con `Money.max of ($0, …)` y cada sumando
   con `Decimal.max of (0.0, …)`.
4. **La inversión computable se reduce en la subvención pública (contrato congelado).** El comentario
   de la `catala-metadata` recoge «del que se excluirá la parte de la adquisición financiada con
   subvenciones o ayudas públicas» y declara la entrada `public_subsidy_amount`; el módulo la resta
   de la cantidad invertida antes de aplicar los porcentajes. Esa frase pertenece a la letra y) del
   mismo apartado uno y no aparece en la letra z), lectura que se registra como duda abierta del
   ticket sin tocar el contrato congelado.
5. **Los requisitos de las letras a) a d) son hechos acreditados del llamador (ADR 003 §4.2 y
   §4.4).** La actividad previa bajo otra titularidad, el domicilio y la actividad de la entidad, la
   persona ocupada a jornada completa, la antigüedad de la sociedad, la escritura pública (o la
   certificación de la cooperativa) y el mantenimiento de las participaciones tres años no se
   reconstruyen: el contrato recibe la inversión ya acreditada y el módulo no los comprueba.
6. **El incremento del 15 % es opcional y su ausencia no es una condición negativa.** `additional_
   increment_conditions_met` agrupa las tres condiciones de los guiones del número 2 —pyme
   innovadora o participada por universidades u organismos de investigación, domicilio en municipio
   en riesgo de despoblamiento o Empresa Emergente de la Comunitat Valenciana—. Si es `false`, el
   incremento vale `$0` sin negar ninguna condición en otra rama (AGENTS.md §1.2).
7. **El arrastre del número 3 no se modela.** «El importe no deducido podrá aplicarse en los tres
   períodos impositivos siguientes» es una decisión del llamador sobre la cuota íntegra autonómica de
   ejercicios posteriores; el contrato congelado no recibe la cuota ni el importe pendiente, así que
   el `scope` publica el importe generado en el ejercicio.
8. **El «10 %» del backlog no pertenece a este artículo.** Los umbrales del ticket incluyen un 10 %
   que no aparece en la letra z); es el tipo de la letra y) del mismo apartado y queda fuera de este
   `scope`. Los porcentajes efectivos del precepto son el 30 % y el 15 %.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner para `docs/wave2_backlog/comunitat_valenciana.json`
(ticket `W2-CV-20`, huella `a7be7415e61429c57679df0a36cbeede64624d5ce19ff57166920392c0d62761`, la del
recongelado del ADR 004 §10) se reproduce completa y sin cambios:

```catala-metadata
declaration scope ValenciaBusinessInvestmentDeduction:
  # Art. 4.Uno.z).1: «podrán deducir en la cuota íntegra autonómica, y con límite de 6.600 euros,
  # el 30 % de las cantidades invertidas durante el ejercicio en la suscripción y desembolso de
  # acciones o participaciones sociales» en las entidades y con los requisitos del precepto.
  input investment_amount content money
  # Art. 4.Uno.z).2: «podrá incrementarse en un 15 % adicional, con límite de 15.000 euros, cuando
  # ... las entidades receptoras de fondos cumplan alguna de las siguientes condiciones»: ser
  # pyme innovadora o estar participada por universidades u organismos de investigación, tener el
  # domicilio fiscal en municipio en riesgo de despoblamiento o ser Empresa Emergente.
  input additional_increment_conditions_met content boolean
  # «del que se excluirá la parte de la adquisición financiada con subvenciones o ayudas públicas»
  # y, en general, la inversión no puede estar subvencionada.
  input public_subsidy_amount content money
  internal deductible_investment content money
  internal base_deduction content decimal
  internal additional_deduction content decimal
  output business_investment_deduction content money
```

```catala
scope ValenciaBusinessInvestmentDeduction:
  # Art. 4.Uno.z).1: la base es «las cantidades invertidas durante el ejercicio en la suscripción y
  # desembolso de acciones o participaciones sociales», minoradas en la subvención pública que
  # declara el contrato congelado (decisión 4). El suelo en `$0` protege de un dato negativo fuera
  # de dominio (ADR 003 §4.1).
  definition deductible_investment equals
    Money.max of ($0, (investment_amount - public_subsidy_amount))

  # Art. 4.Uno.z).1: «el 30 % de las cantidades invertidas [...] con límite de 6.600 euros». Sumando
  # del ADR 004 §10: el producto y el tope se componen en `decimal` (el tope con `Decimal.min`) para
  # que no haya redondeo intermedio; el suelo en `0.0` cubre un dato negativo fuera de dominio
  # (ADR 003 §4.1).
  definition base_deduction equals
    Decimal.max of (0.0,
      (Decimal.min of
        ((decimal of $6,600.00), ((decimal of deductible_investment) * 30%))))

  # Art. 4.Uno.z).2: «podrá incrementarse en un 15 % adicional, con límite de 15.000 euros» cuando
  # concurre una de las condiciones de sus guiones; sin ellas vale `0.0` (decisión 6). El tope de
  # 15.000 euros es independiente del de 6.600 del número 1 (decisión 1) y también se aplica sobre el
  # producto en `decimal` (ADR 004 §10).
  definition additional_deduction equals
    if additional_increment_conditions_met then
      Decimal.max of (0.0,
        (Decimal.min of
          ((decimal of $15,000.00), ((decimal of deductible_investment) * 15%))))
    else 0.0

  # Art. 4.Uno.z).1 y 2 y ADR 004 §10: los dos sumandos topados se suman en `decimal` y la suma se
  # convierte a `money` una sola vez, que es el único redondeo de la magnitud (ADR 003 §3.d.1). No hay
  # ningún producto ni división encadenado sobre `money`, y la suma de dos sumandos no negativos
  # nunca es negativa.
  definition business_investment_deduction equals
    $1.00 * (base_deduction + additional_deduction)
```
