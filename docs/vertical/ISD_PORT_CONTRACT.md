# Contrato del puerto del ISD de una donación genuina (W5-ISD-04)

Puerto de `engine/vertical_ports.py`. Un puerto recibe **hechos ya calificados** y devuelve o
una cifra con evidencia, o el hueco con su ticket. Nunca un tipo fijo ni un importe sin
procedencia: mientras el módulo no esté auditado, el término se publica `unavailable` y no se
suma.

- Ticket de referencia: `W5-ISD-04`
- Módulo: `src/isd/2026/isd_donation_reductions.catala_en.md`
- Estado de la fuente: adaptador `Galicia_isd_ordinary_liquidation` fusionado y ejecutado por `CatalaGiftTaxPort`; `W5-ISD-02` (sujeto pasivo) sigue `pendiente`
- *Scopes* implicados: `Isd_transfer_and_taxable_event`, `Isd_donation_taxpayer`, `Isd_donation_taxable_base`, `IsdDonationTaxableBaseReductions`, `Isd_state_tariff_and_tax`, `Galicia_isd_tariff`, `Galicia_isd_multiplier_coefficient`, `Galicia_isd_donation_reduction_rules`, `Galicia_isd_ordinary_liquidation`

## 1. Entradas que la ruta necesita

- liberalidad, aceptación, méritos o servicios, contraprestación onerosa y título sucesorio: los hechos de los arts. 618, 619 y 623 CC y del art. 3.1 ISD, que el *scope* califica
- valor del bien, cargas y deudas deducibles ya determinados, no negativos
- reducciones del art. 20 con su origen (estatal, propia o mejora de la estatal), ya calculadas por el *scope* de su ticket
- competencia gallega acreditada y las dos aprobaciones autonómicas separadas: escala (art. 21.1) y coeficientes (art. 22.1)

## 2. Salidas exigidas al puerto

- base imponible y base liquidable: las publica el adaptador gallego
- la tarifa que rige —estatal o gallega, nunca la suma— y su origen: los publica el adaptador
- coeficiente multiplicador aplicable: lo publica el adaptador
- cuota íntegra y cuota tributaria del ISD: las publica el adaptador
- cuota líquida y diferencial del ISD: fuera del adaptador, que no aplica deducciones ni retenciones propias del impuesto

## 3. Hueco actual

el sujeto pasivo del art. 5.b) entra como hecho (`recipient_is_physical_person`) y no como acreditación de `W5-ISD-02`, que sigue `pendiente`; las reducciones del art. 20 las publica el *scope* de cada ticket y el adaptador no las recalcula ni las suma

## 4. Qué lo desbloquea

auditoría independiente de `W5-ISD-02` y de la cadena estatal 01-03: entonces el sujeto pasivo podrá acreditarse por su módulo y no por un hecho del llamador

## 5. Cómo se comporta la ruta mientras tanto

El término `isd` es `determined` cuando el adaptador devuelve `Determined`, con la cuota tributaria como importe y las cinco magnitudes (`taxable_base`, `taxable_base_after_reductions`, `gross_tax`, `multiplier_coefficient`, `tax_liability`) como `determinations`. Es `not_applicable` con `NotSubjectArticle3Two` (art. 3.2 ISD) y `unavailable` con `Indeterminate`, sin importe en los dos casos. Un hecho de remuneración no llega a este puerto: sin acto gratuito separable no hay ISD que calcular. La cobertura del adaptador se publica tal cual (`pendiente`) y el adaptador de `engine/vertical_total_burden.py` no sube el estado ni abre la puerta de ADR 010 §6.
