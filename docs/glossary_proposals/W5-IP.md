# W5-IP — Impuesto sobre el Patrimonio (Ley 19/1991) e ITSGF (art. 3 Ley 38/2022)

Filas nuevas que introducen los 25 módulos de `docs/wave5_backlog/ip_itsgf.json`
(`src/ip/2026/` y `src/ip/tests/`), en el formato de `docs/GLOSSARY.md`
(término BOE | identificador Catala | artículo). Los nombres son los de la `catala-metadata`
congelada por el Planner; el resto de etiquetas internas de cada módulo no forma parte de ningún
contrato `produces`/`consumes` y vive en `docs/SYMBOLS_INDEX.md` cuando el módulo se implemente.

Prefijo: **`Ip`** para el Impuesto sobre el Patrimonio y **`Itsgf`** para el Impuesto Temporal de
Solidaridad de las Grandes Fortunas, para que las dos capas del mismo fragmento no colisionen.

## 1. `scope` del fragmento

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Hecho imponible del IP y presunción de continuidad | `IpTaxableEvent` | LIP 1 y 3 |
| Sujeto pasivo por obligación personal y real | `IpTaxpayerObligation` | LIP 2 y 5 |
| Bienes y derechos exentos (patrimonio histórico, arte, ajuar, previsión social, autor) | `IpExemptAssets` | LIP 4.1 a 4.7 |
| Exención de bienes afectos a la actividad | `IpBusinessAssetsExemption` | LIP 4.8.Uno |
| Exención de participaciones en entidades | `IpShareholdingExemption` | LIP 4.8.Dos |
| Exención de la vivienda habitual hasta 300.000 euros | `IpPrimaryResidenceExemption` | LIP 4.9 |
| Atribución de la titularidad de los elementos patrimoniales | `IpAssetAttribution` | LIP 7 |
| Precio aplazado y reserva de dominio | `IpDeferredPriceAllocation` | LIP 8 |
| Deudas deducibles y su valoración | `IpDeductibleDebts` | LIP 25 |
| Base imponible (patrimonio neto) | `IpNetTaxableBase` | LIP 9 |
| Valoración de bienes inmuebles | `IpRealEstateValue` | LIP 10 |
| Valoración de bienes afectos a actividades | `IpBusinessAssetsValue` | LIP 11 |
| Depósitos en cuenta corriente o de ahorro | `IpDepositsValue` | LIP 12 |
| Valores de renta fija (negociados y no) | `IpFixedIncomeSecuritiesValue` | LIP 13 y 14 |
| Valores de renta variable negociados | `IpListedSharesValue` | LIP 15 |
| Valores de renta variable no negociados, IIC y cooperativas | `IpUnlistedSharesValue` | LIP 16 |
| Seguros de vida y rentas | `IpInsuranceAndAnnuitiesValue` | LIP 17 |
| Joyas, vehículos, embarcaciones y aeronaves | `IpMarketValuedMovables` | LIP 18 |
| Objetos de arte y antigüedades | `IpArtAndAntiquesValue` | LIP 19 |
| Derechos reales de disfrute, nuda propiedad y opciones | `IpRightsAndOptionsValue` | LIP 20 y 23 |
| Concesiones administrativas | `IpConcessionsValue` | LIP 21 |
| Derechos de propiedad intelectual e industrial adquiridos | `IpAcquiredIntangibleRightsValue` | LIP 22 |
| Demás bienes y derechos de contenido económico | `IpResidualAssetsValue` | LIP 24 |
| Régimen de determinación de la base y tasación pericial | `IpBaseAssessmentRegime` | LIP 26 y 27 |
| Mínimo exento (autonómico o 700.000 euros) | `IpExemptMinimum` | LIP 28 |
| Base liquidable | `IpLiquidableBase` | LIP 28 |
| Devengo del IP | `IpAccrual` | LIP 29 |
| Escala del IP (autonómica o la del art. 30.2) | `IpStateScale` | LIP 30 |
| Cuota íntegra del IP | `IpGrossTax` | LIP 30 |
| Deducción por impuestos satisfechos en el extranjero | `IpForeignTaxDeduction` | LIP 32 |
| Bonificación de la cuota en Ceuta y Melilla | `IpCeutaMelillaBonus` | LIP 33 |
| Límite conjunto IRPF + IP del 60 por 100 (escudo fiscal) | `IpIrpfJointLimit` | LIP 31 |
| Obligación de declarar del IP | `IpFilingObligation` | LIP 36 y 37 |
| Hecho imponible del ITSGF (más de 3.000.000 de euros) | `ItsgfTaxableEvent` | L38/2022 3.1 a 3.5 |
| Exenciones del ITSGF por remisión al IP | `ItsgfExemptAssets` | L38/2022 3.4 |
| Base imponible del ITSGF | `ItsgfNetTaxableBase` | L38/2022 3.7 y 3.8 |
| Devengo del ITSGF | `ItsgfAccrual` | L38/2022 3.10 |
| Base liquidable del ITSGF (mínimo de 700.000 euros) | `ItsgfLiquidableBase` | L38/2022 3.9 |
| Escala del ITSGF | `ItsgfStateScale` | L38/2022 3.11 |
| Cuota íntegra del ITSGF | `ItsgfGrossTax` | L38/2022 3.11 |
| Límite conjunto IRPF + IP + ITSGF del 60 por 100 | `ItsgfJointLimit` | L38/2022 3.12 |
| Deducción por impuestos extranjeros del ITSGF | `ItsgfForeignTaxDeduction` | L38/2022 3.13 |
| Bonificación de Ceuta y Melilla del ITSGF | `ItsgfCeutaMelillaBonus` | L38/2022 3.14 |
| Cuota a ingresar del ITSGF (menos la cuota del IP satisfecha) | `ItsgfTaxDue` | L38/2022 3.15 |
| Obligación de declarar del ITSGF | `ItsgfFilingObligation` | L38/2022 3.19 y 3.20 |

## 2. Enumeraciones nuevas

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Clase de obligación tributaria del IP: personal, real o ninguna | `IpObligationType` (`Personal`, `Real`, `NoObligation`), en `Ip_taxpayer` | LIP 5.1 |
| Clase de bien a efectos de la tasación pericial contradictoria | `IpAssetClass` (`MovableMarketValued`, `ArtAntiqueOrResidual`, `OtherAssets`), en `Ip_assessment_regime` | LIP 18, 19, 24 y 27 |
| Régimen de determinación de la base imponible | `IpAssessmentRegime` (`Direct`, `Indirect`), en `Ip_assessment_regime` | LIP 26 |

`IpObligationType` se declara en `Ip_taxpayer` y `Itsgf_taxable_event` la importa con
`> Using Ip_taxpayer` y la cita como `Ip_taxpayer.IpObligationType`: el art. 3.Cinco L38/2022 remite a
los sujetos pasivos del IP y duplicar la enumeración rompería `AGENTS.md` §1.3.

## 3. Campos nuevos de los contratos

| Término BOE | Identificador Catala | Artículo |
| :--- | :--- | :--- |
| Patrimonio neto del sujeto pasivo | `net_wealth` | LIP 1.2, 9 y 25; L38/2022 3.8 |
| Bienes y derechos exentos | `exempt_assets_value` | LIP 4 |
| Deudas deducibles | `deductible_debts_value` | LIP 25 |
| Parte proporcional de las deudas de bienes parcialmente exentos | `exempt_asset_debt_proportion` | LIP 25.3 |
| Valor exento de la vivienda habitual | `exempt_value` | LIP 4.9 |
| Cuota por atribución de la titularidad | `attributed_share` | LIP 7.3 |
| Mínimo exento aplicable | `exempt_minimum` | LIP 28.1 y 28.2 |
| Base liquidable | `liquidable_base` | LIP 28; L38/2022 3.9 |
| Fecha de devengo (31 de diciembre) | `accrual_date` | LIP 29; L38/2022 3.10 (reutiliza `Fiscal_types.TaxPeriod.accrual_date`) |
| Cuota íntegra | `gross_tax` | LIP 30; L38/2022 3.11 (mismo nombre que en `Beckham_tax_liability`) |
| Tipo medio efectivo del gravamen, en `decimal` | `effective_average_rate` | LIP 32.2 |
| Importe de la deducción por impuestos extranjeros | `deduction_amount` | LIP 32.1 |
| Parte proporcional de la cuota de Ceuta y Melilla | `asset_share` | LIP 33.1; L38/2022 3.14 |
| Importe de la bonificación de Ceuta y Melilla | `bonus_amount` | LIP 33.1; L38/2022 3.14 |
| Límite conjunto del 60 por 100 | `limit_amount` | LIP 31.1; L38/2022 3.12.1 |
| Cuotas computadas en el límite conjunto | `quotas_considered` | LIP 31.1 |
| Exceso sobre el límite conjunto | `excess_amount` | LIP 31.1.c) |
| Reducción aplicada a la cuota del impuesto | `reduction_amount` | LIP 31.1.c); L38/2022 3.12.1 |
| Cuota del impuesto tras el límite conjunto | `net_gross_tax` | LIP 31; L38/2022 3.12 |
| Cuota del IP efectivamente satisfecha que deduce el ITSGF | `ip_quota_deductible` | L38/2022 3.15 |
| Cuota a ingresar | `tax_due` | LIP 37; L38/2022 3.15 |
| Obligación de presentar declaración | `filing_obligation` | LIP 37; L38/2022 3.19 |

## 4. Nombres reutilizados sin cambios

`ScaleBracket` (`bracket_floor`, `bracket_width`, `applicable_rate`), `ProgressiveScale`
(`scale_brackets`, `base_amount`, `scale_gross_tax`), `taxable_base`, `payment_on_account` no se
redefinen; `net_wealth`, `liquidable_base`, `exempt_minimum` y `net_gross_tax` **no existían** en
`docs/GLOSSARY.md` y se proponen aquí porque los consumen varios módulos y el motor de carga total de
la Oleada 7.

## 5. Colisiones comprobadas

- `base_amount` ya está tomado por `Fiscal_math.ProgressiveScale`: el mínimo exento y las bases del IP
  usan `exempt_minimum`, `taxable_base` y `liquidable_base`, nunca `base_amount`.
- `gross_tax` y `taxable_base` ya existen (Beckham y ISD): se reutilizan con el mismo significado y no
  se duplican con prefijo `ip_`.
- `accrual_date` es el de `Fiscal_types.TaxPeriod`: el devengo del IP y del ITSGF lo reutiliza.
