> Using Navarre_exempt_income

# Tests (Oracle) — W2-NA-02 Rentas exentas con límite cuantitativo y total exento (Navarra, art. 7)

**Oracle ciego.** Todos los resultados esperados de este fichero están calculados a mano desde el
texto fijado de la Ley Foral del IRPF de Navarra y de la `catala-metadata` congelada en
`docs/wave2_backlog/navarra.json` (huella `bada3856618d10d2a71efba66d6b0e157886d675597c81d89496ce025f67cc4b`).
No procede de ninguna ejecución del módulo ni de sus tests (`AGENTS.md` §1.9 y §5.2). Si un caso
falla, se escala con el cierre JSON del ticket sin tocar la cifra esperada.

Texto fijado: `sources/ccaa/2026/navarra/BON-n-2008-90013.md` (Decreto Foral Legislativo 4/2008,
commit `5e54720246ed751d514d34ea7335c2b88a78725c`), art. 7 (líneas 271-467), en los supuestos con
límite propio que modela el scope `NavarreCappedExemptions`:

- Art. 7.c): indemnización por despido o cese «en la cuantía establecida con carácter obligatorio en
  el Estatuto de los Trabajadores» y «El importe de la indemnización exenta [...] tendrá como límite
  máximo la cantidad de 180.000 euros.» El límite se mide sobre la indemnización exenta, no sobre la
  satisfecha; la parte obligatoria entra como `legally_mandatory_dismissal_indemnity`.
- Art. 7.n): rendimientos del trabajo realizados en el extranjero, «con el límite máximo de 60.000
  euros anuales».
- Art. 7.w): premio por invención de activos intangibles, «El límite máximo será de 30.000 euros por
  cada una de las invenciones realizadas».
- Art. 7.x): rendimientos destinados a adquirir participaciones de la empresa, «con un límite de
  20.000 euros anuales».
- Art. 7.z).1.º: ayudas FEAGA y ayudas FEADER, «El importe máximo y conjunto de la exención
  correspondiente a las ayudas citadas en el párrafo anterior no podrá superar 20.000 euros.»
- Art. 7.z).2.º: ayudas para la transformación de flotas y modernización del transporte, con el
  mismo límite propio: «El importe máximo y conjunto [...] no podrá superar 20.000 euros.» Son dos
  límites independientes, uno por cada ordinal del art. 7.z), de modo que
  `exempt_agricultural_aids = min($20,000.00; feaga_feader_aid) + min($20,000.00; fleet_conversion_aid)`.
- `NavarreExemptIncome.exempt_income_total` suma las rentas exentas sin límite propio
  (`uncapped_exempt_income`, art. 7.a) a 7.z) en sus supuestos no capados) y las ya acotadas por el
  scope anterior (`capped_exempt_income`).

Reglas de cálculo:

```
  exempt_dismissal_indemnity  = min($180,000.00 ; dismissal_indemnity ; legally_mandatory_dismissal_indemnity)
  exempt_foreign_work_income  = min($60,000.00  ; foreign_work_income)
  exempt_invention_reward_income = min($30,000.00 ; invention_reward_income)
  exempt_share_purchase_income = min($20,000.00 ; share_purchase_income)
  exempt_agricultural_aids    = min($20,000.00  ; feaga_feader_aid) + min($20,000.00 ; fleet_conversion_aid)
  exempt_income_total         = uncapped_exempt_income + capped_exempt_income
```

## Fronteras por umbral

Para cada umbral `u` se prueban `u - 0,01`, `u` y `u + 0,01`, y el punto `$0.00` (con `$0.01` en los
casos de primer céntimo).

| Umbral | Caso | Entrada | Resultado |
| ---: | :--- | ---: | ---: |
| $180,000.00 (art. 7.c) | Zero | $0.00 | $0.00 |
| $180,000.00 (art. 7.c) | Below | $179,999.99 | $179,999.99 |
| $180,000.00 (art. 7.c) | At | $180,000.00 | $180,000.00 |
| $180,000.00 (art. 7.c) | Above | $180,000.01 | $180,000.00 |
| $180,000.00 (art. 7.c) | Mandatory lower | obligatoria $150,000.00 de $200,000.00 | $150,000.00 |
| $60,000.00 (art. 7.n) | Zero | $0.00 | $0.00 |
| $60,000.00 (art. 7.n) | Below | $59,999.99 | $59,999.99 |
| $60,000.00 (art. 7.n) | At | $60,000.00 | $60,000.00 |
| $60,000.00 (art. 7.n) | Above | $60,000.01 | $60,000.00 |
| $30,000.00 (art. 7.w) | Zero | $0.00 | $0.00 |
| $30,000.00 (art. 7.w) | Below | $29,999.99 | $29,999.99 |
| $30,000.00 (art. 7.w) | At | $30,000.00 | $30,000.00 |
| $30,000.00 (art. 7.w) | Above | $30,000.01 | $30,000.00 |
| $20,000.00 (art. 7.x y 7.z) | Zero / un céntimo | $0.01 en cada ayuda | $0.01 y $0.02 |
| $20,000.00 (art. 7.x y 7.z) | Below | $19,999.99 en cada ayuda | $19,999.99 y $39,999.98 |
| $20,000.00 (art. 7.x y 7.z) | At | $20,000.00 en cada ayuda | $20,000.00 y $40,000.00 |
| $20,000.00 (art. 7.x y 7.z) | Above | $20,000.01 en cada ayuda | $20,000.00 y $40,000.00 |
| $20,000.00 (art. 7.z, límites separados) | FEAGA y flotas | $15,000.00 + $15,000.00 | $30,000.00 |

En los casos de despido la indemnización satisfecha y la obligatoria coinciden, salvo el caso
`Mandatory_Lower` que aísla el límite de la cuantía obligatoria. En los casos del art. 7.z se
prueban las dos ayudas por separado y conjuntamente.

## Total exento (art. 7.a a 7.z)

| Caso | `uncapped_exempt_income` | `capped_exempt_income` | Total |
| :--- | ---: | ---: | ---: |
| Cero | $0.00 | $0.00 | $0.00 |
| Positivo | $1,200.50 | $3,450.25 | $4,650.75 |
| Un céntimo | $0.01 | $0.00 | $0.01 |
| `negative_money` | -$100.00 | $500.00 | $400.00 |

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA02_Dismissal_Zero:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Dismissal_Zero:
  # Frontera $0.00 del umbral $180,000.00 del art. 7.c): sin indemnización no hay exención.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Dismissal_Below_Threshold:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Dismissal_Below_Threshold:
  # u - 0,01 del art. 7.c): $179,999.99 < $180,000.00, exenta íntegra.
  definition result.dismissal_indemnity equals $179,999.99
  definition result.legally_mandatory_dismissal_indemnity equals $179,999.99
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $179,999.99
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Dismissal_At_Threshold:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Dismissal_At_Threshold:
  # u del art. 7.c): en el límite exacto de $180,000.00 la exención es íntegra.
  definition result.dismissal_indemnity equals $180,000.00
  definition result.legally_mandatory_dismissal_indemnity equals $180,000.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $180,000.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Dismissal_Above_Threshold:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Dismissal_Above_Threshold:
  # u + 0,01 del art. 7.c): $180,000.01 excede el máximo y la exención se acota a $180,000.00.
  definition result.dismissal_indemnity equals $180,000.01
  definition result.legally_mandatory_dismissal_indemnity equals $180,000.01
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $180,000.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Dismissal_Mandatory_Lower:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Dismissal_Mandatory_Lower:
  # Art. 7.c), párrafo primero: solo está exenta la cuantía obligatoria del Estatuto.
  # De $200,000.00 satisfechos, la parte obligatoria es $150,000.00 < $180,000.00.
  definition result.dismissal_indemnity equals $200,000.00
  definition result.legally_mandatory_dismissal_indemnity equals $150,000.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $150,000.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Foreign_Work_Zero:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Foreign_Work_Zero:
  # Frontera $0.00 del umbral $60,000.00 del art. 7.n).
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Foreign_Work_Below_Threshold:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Foreign_Work_Below_Threshold:
  # u - 0,01 del art. 7.n): $59,999.99 < $60,000.00, exenta íntegra.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $59,999.99
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $59,999.99
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Foreign_Work_At_Threshold:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Foreign_Work_At_Threshold:
  # u del art. 7.n): $60,000.00 exactos, exenta íntegra.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $60,000.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $60,000.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Foreign_Work_Above_Threshold:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Foreign_Work_Above_Threshold:
  # u + 0,01 del art. 7.n): $60,000.01 se acota al máximo de $60,000.00.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $60,000.01
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $60,000.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Invention_Zero:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Invention_Zero:
  # Frontera $0.00 del umbral $30,000.00 del art. 7.w).
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Invention_Below_Threshold:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Invention_Below_Threshold:
  # u - 0,01 del art. 7.w): $29,999.99 < $30,000.00 por invención.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $29,999.99
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $29,999.99
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Invention_At_Threshold:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Invention_At_Threshold:
  # u del art. 7.w): $30,000.00 por invención, exenta íntegra.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $30,000.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $30,000.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Invention_Above_Threshold:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Invention_Above_Threshold:
  # u + 0,01 del art. 7.w): $30,000.01 se acota al máximo de $30,000.00.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $30,000.01
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $0.00
  definition result.fleet_conversion_aid equals $0.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $30,000.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Share_And_Aids_Zero_And_One_Cent:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Share_And_Aids_Zero_And_One_Cent:
  # Fronteras $0.00 y $0.01 del umbral $20,000.00 (arts. 7.x, 7.z.1.º y 7.z.2.º).
  # Con $0.01 en cada ayuda: $0.01 exento por participaciones y $0.01 + $0.01 = $0.02 agrario.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.01
  definition result.feaga_feader_aid equals $0.01
  definition result.fleet_conversion_aid equals $0.01
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.01
  assertion result.exempt_agricultural_aids = $0.02

#[test]
declaration scope TestOracle_Navarre_W2NA02_Share_And_Aids_Below_Threshold:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Share_And_Aids_Below_Threshold:
  # u - 0,01 del umbral $20,000.00: cada ayuda exenta íntegra; las dos de 7.z suman $39,999.98.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $19,999.99
  definition result.feaga_feader_aid equals $19,999.99
  definition result.fleet_conversion_aid equals $19,999.99
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $19,999.99
  assertion result.exempt_agricultural_aids = $39,999.98

#[test]
declaration scope TestOracle_Navarre_W2NA02_Share_And_Aids_At_Threshold:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Share_And_Aids_At_Threshold:
  # u del umbral $20,000.00: $20,000.00 + $20,000.00 = $40,000.00 de ayudas exentas.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $20,000.00
  definition result.feaga_feader_aid equals $20,000.00
  definition result.fleet_conversion_aid equals $20,000.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $20,000.00
  assertion result.exempt_agricultural_aids = $40,000.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Share_And_Aids_Above_Threshold:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Share_And_Aids_Above_Threshold:
  # u + 0,01 del umbral $20,000.00: las tres exenciones se acotan a $20,000.00 cada una.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $20,000.01
  definition result.feaga_feader_aid equals $20,000.01
  definition result.fleet_conversion_aid equals $20,000.01
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $20,000.00
  assertion result.exempt_agricultural_aids = $40,000.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Agricultural_Aids_Separate_Ordinals:
  output result scope Navarre_exempt_income.NavarreCappedExemptions

scope TestOracle_Navarre_W2NA02_Agricultural_Aids_Separate_Ordinals:
  # Art. 7.z).1.º y 2.º: cada ordinal tiene su propio máximo de $20,000.00.
  # $15,000.00 de FEAGA/FEADER + $15,000.00 de flotas = $30,000.00 exentos.
  definition result.dismissal_indemnity equals $0.00
  definition result.legally_mandatory_dismissal_indemnity equals $0.00
  definition result.foreign_work_income equals $0.00
  definition result.invention_reward_income equals $0.00
  definition result.share_purchase_income equals $0.00
  definition result.feaga_feader_aid equals $15,000.00
  definition result.fleet_conversion_aid equals $15,000.00
  assertion result.exempt_dismissal_indemnity = $0.00
  assertion result.exempt_foreign_work_income = $0.00
  assertion result.exempt_invention_reward_income = $0.00
  assertion result.exempt_share_purchase_income = $0.00
  assertion result.exempt_agricultural_aids = $30,000.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Exempt_Total_Zero:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope TestOracle_Navarre_W2NA02_Exempt_Total_Zero:
  # Sin rentas exentas el total es $0.00.
  definition result.uncapped_exempt_income equals $0.00
  definition result.capped_exempt_income equals $0.00
  assertion result.exempt_income_total = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA02_Exempt_Total_Positive:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope TestOracle_Navarre_W2NA02_Exempt_Total_Positive:
  # Suma de las exentas sin límite del art. 7 y de las ya acotadas por los límites del art. 7:
  # $1,200.50 + $3,450.25 = $4,650.75.
  definition result.uncapped_exempt_income equals $1,200.50
  definition result.capped_exempt_income equals $3,450.25
  assertion result.exempt_income_total = $4,650.75

#[test]
declaration scope TestOracle_Navarre_W2NA02_Exempt_Total_One_Cent:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope TestOracle_Navarre_W2NA02_Exempt_Total_One_Cent:
  # El primer céntimo exento se conserva: $0.01 + $0.00 = $0.01.
  definition result.uncapped_exempt_income equals $0.01
  definition result.capped_exempt_income equals $0.00
  assertion result.exempt_income_total = $0.01

#[test]
declaration scope TestOracle_Navarre_W2NA02_Exempt_Total_Negative_Money:
  output result scope Navarre_exempt_income.NavarreExemptIncome

scope TestOracle_Navarre_W2NA02_Exempt_Total_Negative_Money:
  # Clase negative_money: una entrada negativa fuera de dominio no rompe la suma del total;
  # -$100.00 + $500.00 = $400.00.
  definition result.uncapped_exempt_income equals -$100.00
  definition result.capped_exempt_income equals $500.00
  assertion result.exempt_income_total = $400.00
```
