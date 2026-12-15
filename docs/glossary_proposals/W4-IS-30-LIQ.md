# W4-IS-30-LIQ — Cuota líquida ordinaria del Impuesto sobre Sociedades (adaptador `Lis_net_tax`)

Términos nuevos que introduce el adaptador del art. 30.2 de la LIS, en el formato de `docs/GLOSSARY.md`
(término BOE | identificador Catala | tipo | artículo). No es un ticket del Planner: su interfaz es la
que fija `src/lis/2026/lis_net_tax.catala_en.md` y el ADR 053.

Los nombres ya fijados en `docs/GLOSSARY.md` se reutilizan tal cual y **no** se proponen: `taxable_base`
(base imponible del art. 10.1), `gross_tax` y `gross_tax_status` (cuota íntegra del art. 30.1 y su
estado, W4-IS-30), `single_tax_rate`, `single_tax_rate_applies`, `applicable_scale` y `scale_applies`
(art. 29.1, W4-IS-06) y `state_gross_tax` (la cuota íntegra estatal del IRPF, arts. 62 a 66 LIRPF).

## Términos del adaptador

| Término BOE | Identificador Catala | Tipo | Artículo |
| :--- | :--- | :--- | :--- |
| Cuota líquida del Impuesto sobre Sociedades | `net_tax` | `optional of money` | Art. 30.2 |
| Estado de la cuota líquida | `net_tax_status` | `LisNetTaxStatus` | Arts. 30.2 y 30 bis |
| Resultado discriminado de la cuota líquida | `LisNetTaxOutcome` | `structure` con `net_tax_status` y `net_tax` | Art. 30.2 |
| Acreditación de que no procede ninguna bonificación ni deducción | `net_tax_adjustments_certification` | `LisNetTaxAdjustmentsCertification` | Art. 30.2 |
| Entidad obligada a la tributación mínima | `entity_subject_to_article_30_bis` | `boolean` | Art. 30 bis, párrafo primero |

## Constructores de `LisNetTaxAdjustmentsCertification`

| Constructor | Significado | Precepto |
| :--- | :--- | :--- |
| `NetTaxAdjustmentsCertifiedNil` | El llamador acredita que sobre la cuota íntegra no procede ninguna bonificación ni deducción | Art. 30.2 |
| `NetTaxAdjustmentsPresentOrNotCertified` | Procede alguna, o no consta que no proceda ninguna | Art. 30.2 |

## Constructores de `LisNetTaxStatus`

| Constructor | Significado | Precepto |
| :--- | :--- | :--- |
| `NetTaxDetermined` | Hay cuota líquida ordinaria publicable | Art. 30.2 |
| `GrossTaxNotDetermined` | La cuota íntegra del art. 30.1 no se publica: base no determinada, base negativa, art. 105 o régimen de tipos indeterminado | Arts. 30.1 y 30.2 |
| `NetTaxAdjustmentsPresent` | Hay bonificaciones o deducciones aplicables, o su ausencia no consta | Art. 30.2 |
| `Article30BisNotModeled` | La entidad está obligada a la tributación mínima y la líquida ordinaria no es la cuota líquida del ejercicio | Art. 30 bis |

## Notas de nomenclatura

1. **`net_tax` y no `cuota_liquida`.** El proyecto nombra en inglés los identificadores Catala y reserva
   el español para el término del BOE; el ADR 050 fijó `gross_tax` para la íntegra y este adaptador usa
   la pareja `gross_tax` / `net_tax` para que las dos cuotas se distingan por el nombre.
2. **No se propone ningún nombre para la cuota a ingresar.** `net_tax` es la cuota líquida ordinaria del
   art. 30.2, no la cuota diferencial: los pagos a cuenta, las retenciones y la tributación mínima del
   art. 30 bis no están modelados y el glosario no debe sugerir que esta cifra los incluye.
3. **`net_tax_adjustments_certification` es una acreditación, no un importe.** No existe ningún término
   para el importe de las bonificaciones ni de las deducciones porque el adaptador no las recibe: darles
   nombre sugeriría que se suman o se restan en algún punto de la cadena.
