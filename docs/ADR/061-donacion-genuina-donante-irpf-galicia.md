# ADR-061: Donación genuina frente a remuneración y donante como actor del IRPF en la donación de Galicia

- **Fecha:** 2026-12-16
- **Estado:** Aceptado para entrega en rama; sujeto a revisión personal antes de fusionar. No
  declara `auditado` ninguno de los tickets que compone ni `validado_aeat` ningún módulo.
- **Artículos afectados:** Código Civil arts. 618, 619, 620 y 623; Ley 29/1987 (ISD) arts. 3.1.a),
  3.1.b), 3.1.c), 3.2, 4, 5.a), 5.b), 5.c) y 9.1.b); Ley 35/2006 (LIRPF) arts. 33.1, 33.3.b),
  33.3.c), 34.1.a) y 36.
- **Fuentes:** `sources/aux/2026/BOE-A-1889-4763.md` (Código Civil, BOE-A-1889-4763),
  `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
  `ecc4d995586c21893790b4a1b83594d88cdb9b58`) y `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`
  (BOE-A-2006-20764). Las tres están fijadas en `sources/MANIFEST.json`. No se usa ninguna fuente
  no autorizada, ni consulta vinculante, ni escala, reducción o bonificación autonómica nueva.

## 0. Qué cierra este ADR y qué deja abierto

La entrega ordinaria del 15-12-2026 (`docs/AUDIT_W5_ISD_PAZOS_2026-12-15.md`) dejó dos huecos que
este ADR resuelve en la capa de integración y no en los tickets congelados:

1. **`W5-ISD-02` puede publicar un contribuyente de donación sobre una retribución.** `IsdDonationTaxpayer`
   no recibe la naturaleza de la entrega: su contrato afirma que el llamador ya calificó el título
   lucrativo (`ADR 012` §1 y §4). Si un integrador lo invoca con una retribución encubierta, el
   módulo devuelve `DoneeOrFavouredParty`, `obligation_to_pay_tax = true` y, con los hechos del
   art. 4.2, una base presumida consumible. No hay ninguna puerta ejecutable en el repositorio que
   impida ese camino.
2. **El donante no aparece como actor del IRPF en la cadena gallega.** `W5-ISD-01` publica
   `donor_capital_gain_subject_to_personal_income_tax`, pero ni el adaptador de liquidación
   ordinaria (`W5-ISD-GA`, `GaliciaIsdOrdinaryLiquidation`) ni ningún otro módulo publica el
   importe de esa ganancia o pérdida, de modo que el integrador no tiene un puerto que enlazar con
   la base del ahorro.

Los dos huecos se cierran con un **módulo de integración nuevo**, no tocando la `catala-metadata`
congelada de `W5-ISD-02`. Las dos preguntas que quedan para el Planner se enuncian en §5.

## 1. La puerta de la liberalidad: fuera de `W5-ISD-02`, no dentro

El texto que separa la donación de la retribución es el del Código Civil:

> «La donación es un acto de liberalidad por el cual una persona dispone gratuitamente de una cosa en
> favor de otra, que la acepta.» (`sources/aux/2026/BOE-A-1889-4763.md:6538`)

> «Es también donación la que se hace a una persona por sus méritos o por los servicios prestados al
> donante, siempre que no constituyan deudas exigibles, o aquella en que se impone al donatario un
> gravamen inferior al valor de lo donado.» (`:6542`)

> «La donación se perfecciona desde que el donante conoce la aceptación del donatario.» (`:6558`)

La lectura que ya fijó `W5-ISD-01` (`ADR 024` §2 y §4) se mantiene sin cambios: la donación
remuneratoria del art. 619 es donación cuando el servicio **no** constituye deuda exigible; cuando
la constituye, la entrega es `PayableServicePayment` y **no es donación**. La novedad de este ADR no
está en la clasificación —la publica un ticket auditado— sino en **dónde se aplica**:

- **No se añade `transfer_nature` a `IsdDonationTaxpayer`.** Sería la solución natural, pero esa
  `catala-metadata` está congelada por el Planner y la recongeló el `ADR 042`; el integrador no
  reescribe un contrato congelado para tapar un hueco de cableado (`AGENTS.md` §5.1).
- **La puerta se publica en el módulo de integración**, que sí invoca `IsdDonationTaxpayer` y
  **no deja pasar** sus salidas cuando la entrega no entra en el hecho imponible del art. 3.1.b)
  ISD: `donee_taxpayer` y `donee_presumed_taxable_base` son `Absent` y
  `donee_obligation_to_pay_tax` es `false`. Una retribución encubierta no obtiene contribuyente, ni
  obligación, ni base consumible.
- **La puerta es la del impuesto, no la de la donación civil.** El art. 5.b) obliga «en las
  donaciones y demás transmisiones lucrativas «inter vivos» equiparables» al donatario **o el
  favorecido**: el negocio gratuito residual del art. 3.1.b) tiene favorecido obligado al pago
  aunque no sea donación de los arts. 618 y 619 CC. El módulo publica por separado
  `isd_donation_scope_applies` (las tres naturalezas gratuitas del art. 3.1.b) y
  `civil_code_donation_scope_applies` (arts. 618 y 619 CC); la primera es la puerta del sujeto
  pasivo y la segunda la seña de la donación civil. Confundirlas dejaba sin contribuyente un
  supuesto que el precepto sí grava.
- **Las dos condiciones del perceptor son excluyentes.** Un ente sin personalidad jurídica no es
  persona jurídica ni persona física y no se trata como sociedad: sin las dos condiciones no hay
  puerta y no se publica sujeto pasivo. Es la misma precaución que tomó el adaptador de liquidación
  ordinaria (`ADR 042` §2).
- **No es una condición negativa para silenciar un `Conflict`.** El módulo no niega ninguna
  condición de otro módulo para evitar un choque: publica el desenlace del art. 618 y 619 CC como
  puerta de su propia salida (`AGENTS.md` §1.2).

## 2. El negocio gratuito residual no es donación, pero sí genera ganancia en el donante

La distinción no es la misma en los dos impuestos y el módulo la publica por separado:

| Naturaleza (`IsdTransferNature`) | ¿Scope de donaciones (arts. 618 y 619 CC)? | ¿Ganancia o pérdida del donante (art. 33.1 LIRPF)? |
| :--- | :---: | :---: |
| `LucrativeInterVivos` | Sí | Sí, salvo bienes del art. 20.6 ISD |
| `RemuneratoryInterVivos` | Sí | Sí, salvo bienes del art. 20.6 ISD |
| `OtherGratuitousInterVivos` | No (sí en el hecho imponible del art. 3.1.b) ISD, con favorecido obligado) | Sí, salvo bienes del art. 20.6 ISD |
| `PayableServicePayment` | No | No |
| `OnerousTransmission` | No | No |
| `SuccessionOrLifeInsurance` | No | No |

La razón de la asimetría es literal: el art. 3.1.b) ISD grava «cualquier otro negocio jurídico a
título gratuito, «intervivos»», mientras el art. 33.1 LIRPF grava la variación patrimonial puesta de
manifiesto «con ocasión de cualquier alteración en la composición» del patrimonio. Una entrega
gratuita sin liberalidad acreditada altera el patrimonio del transmitente y no es donación civil: el
ISD la grava y el IRPF del donante la grava también, pero el perceptor no es donatario del art. 5.b)
ISD en el sentido de los arts. 618 y 619 CC. El módulo lo dice con dos salidas distintas y no
obliga al llamador a elegir una de las dos lecturas.

## 3. El donante como actor del IRPF

El importe se calcula con el módulo auditado `Capital_gains_rules.CapitalGainOrLoss` (ticket
`W1-08`), invocado desde el adaptador:

- `transmission_title` se fija en `Lucrative`: la donación es transmisión lucrativa.
- `is_transmission` se fija en `true`: la donación es una transmisión y el art. 34.1.b) no es su
  supuesto.
- `isd_transmission_value` e `isd_acquisition_value` son los valores del art. 36: «tomando por
  importe real de los valores respectivos aquéllos que resulten de la aplicación de las normas del
  Impuesto sobre Sucesiones y Donaciones, sin que puedan exceder del valor de mercado»
  (`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:1522`).
- `acquisition_title` lo aporta el llamador: el donante pudo adquirir a título oneroso o lucrativo.

El adaptador **no reimplementa** arts. 34, 35 o 36: publica `donor_capital_gain_or_loss` como
`optional of money`, `Present` solo cuando la clasificación auditada afirma la sujeción, y conserva
el signo (una pérdida es un importe negativo, `ADR 003` §4.1 y §4.4). El puerto que lo consume es
`Tax_bases_integration.SavingsTaxBase.savings_capital_gain_or_loss`; el neto con los rendimientos
del ahorro y con las pérdidas pendientes de ejercicios anteriores es contrato de `W1`, no de esta
donación, y el adaptador se detiene en el importe.

**Decisión sobre el suelo de mercado de `W1-08`.** Para una transmisión lucrativa,
`Capital_gain_or_loss` calcula `real_transmission_amount = min(valor ISD, valor de mercado)` y
después aplica el suelo del art. 35.2 (`max` con el valor de mercado), de modo que el valor de
transmisión resulta ser el de mercado cuando el del ISD es inferior. Es una lectura **discutible**:
el art. 36 fija el valor del ISD como importe real con un **techo** de mercado, y el suelo del
art. 35.2 se refiere al «importe real del valor de enajenación», que en una donación no existe. El
adaptador **no corrige** `W1-08` —no es su contrato y el módulo está auditado—, hereda su aritmética
y la declara aquí como límite: el importe del donante está calculado con la lectura del suelo que
hoy tiene el módulo auditado. La pregunta queda en §5.2 y en el cierre como `unknown`; ningún
importe de esta entrega se presenta como validado ante la AEAT.

## 4. Contrato del módulo

`Galicia_isd_donation_and_donor_irpf` (`src/ccaa/2026/galicia/galicia_isd_donation_and_donor_irpf.catala_en.md`),
scope `GaliciaIsdDonationAndDonorIrpf`. Compone tres *scope* ya existentes y no transcribe ningún
precepto nuevo en su `catala-metadata`: `IsdTransferClassification` y `IsdDonationTaxpayer`
(`W5-ISD-01` y `W5-ISD-02`) y `CapitalGainOrLoss` (`W1-08`).

Salidas y su precepto:

| Salida | Tipo | Precepto |
| :--- | :--- | :--- |
| `transfer_nature` | `IsdTransferNature` | ISD 3.1.a), 3.1.b) y 3.1.c); CC 618, 619 y 623 |
| `isd_donation_scope_applies` | `boolean` | ISD 3.1.b), 3.2 y 5.b) |
| `civil_code_donation_scope_applies` | `boolean` | CC 618 y 619 |
| `hidden_remuneration_outside_donation_scope` | `boolean` | CC 619, «siempre que no constituyan deudas exigibles» |
| `donor_capital_gain_subject_to_personal_income_tax` | `boolean` | LIRPF 33.1, 33.3.b), 33.3.c) y 36 |
| `donor_capital_gain_or_loss` | `optional of money` | LIRPF 34.1.a) y 36 |
| `donee_taxpayer` | `optional of IsdDonationTaxpayerKind` | ISD 3.2, 4.2 y 5.b) |
| `donee_obligation_to_pay_tax` | `boolean` | ISD 3.2 y 5.b) |
| `donee_presumed_taxable_base` | `optional of money` | ISD 4.2 (tensión con la puerta del 3.1.b: §5.4) |

Es un adaptador de integración, como `GaliciaIsdOrdinaryLiquidation`: no tiene ticket del Planner,
no eleva a `auditado` ninguno de los tickets que invoca y no declara nada ante la AEAT.

## 5. Preguntas abiertas para el Planner (bloqueo declarado, no silenciado)

1. **¿Debe `W5-ISD-02` recibir la naturaleza de la entrega?** Hoy la puerta de la liberalidad vive en
   el módulo de integración; un llamador que invoque `IsdDonationTaxpayer` directamente sigue
   obteniendo un contribuyente sobre una retribución. Cerrarlo exige recongelar su `catala-metadata`
   con una entrada `transfer_nature` (o un booleano `civil_code_donation`) y declarar la excepción
   del art. 619 in fine dentro del ticket. Este ADR no lo hace sin el Planner.
2. **¿Cuál es el valor de transmisión del donante cuando el valor del ISD es inferior al de
   mercado?** El art. 36 lo fija como el valor del ISD «sin que puedan exceder del valor de
   mercado», y `W1-08` aplica además el suelo del art. 35.2. Hace falta el contraste con ≥2 casos del
   Manual Práctico de Renta o de Renta WEB Open para cerrar la lectura; sin ese contraste, el
   importe es `unknown` y así se entrega.
3. **¿La base presumida del art. 4.2 usa el valor del art. 9.1.b) bruto o neto de cargas y deudas?**
   El adaptador recibe el importe ya determinado por el llamador, como el propio `W5-ISD-02`
   documenta; no lo decide aquí.
4. **¿Puede convivir la presunción del art. 4.2 ISD con la puerta del art. 3.1.b)?** El art. 4.2
   presume «la existencia de una transmisión lucrativa» en las «adquisiciones a título oneroso
   realizadas por los ascendientes» como representantes de sus descendientes menores, y una
   adquisición onerosa la califica `W5-ISD-01`
   como `OnerousTransmission`, que cierra la puerta del art. 3.1.b) y con ella la base. Los casos del
   adaptador afirman la presunción con `onerous_consideration_paid = false`, es decir, negando el
   hecho que el precepto describe. El adaptador publica la salida con los hechos que aporta el
   llamador y **no resuelve** la tensión: queda como `unknown` hasta que el Planner decida si la
   presunción entra antes de la calificación (para reabrir la puerta del donatario) o si el adaptador
   no debe publicar base alguna en ese vértice.
