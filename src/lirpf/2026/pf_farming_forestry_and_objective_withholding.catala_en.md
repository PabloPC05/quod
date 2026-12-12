> Module Pf_farming_forestry_and_objective_withholding

# W4-PF-04 — Retenciones sobre actividades agrícolas, ganaderas, forestales y empresariales en estimación objetiva

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/pagos_a_cuenta.json`, ticket `W4-PF-04`; artículos: RIRPF 95.4, RIRPF 95.5, RIRPF 95.6). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `be69f55883ea831ad325a693d281c10d1f373476fc5b30df544409467eaa9a42`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration PfEconomicActivityClass:
  # Arts. 95.4, 95.5 y 95.6 RIRPF: clases de rendimiento de actividades económicas distintas de
  # las profesionales. El constructor de la estimación objetiva se elige con la tabla de epígrafes
  # del art. 95.6.2.º.
  -- AgriculturalOrLivestockActivity
  -- PorkOrPoultryFatteningActivity
  -- ForestryActivity
  -- BusinessActivityUnderObjectiveEstimation

declaration scope PfFarmingForestryAndObjectiveWithholding:
  input activity_class content PfEconomicActivityClass
  # Art. 95.4, 95.5 y 95.6: los porcentajes del 1 y el 2 por ciento los fija
  # Withholdings.FixedWithholdings (W1-18) con las clases `AgriculturalOrLivestockActivity`
  # (2 por ciento, o 1 por ciento si es engorde de porcino o avicultura), `ForestryActivity`
  # (2 por ciento) y `BusinessActivityUnderObjectiveEstimation` (1 por ciento). Este scope
  # consume el tipo y no lo reconstruye.
  input withholding_rate content decimal
  input gross_income_paid content money
  # Arts. 95.4 y 95.5: los porcentajes se aplican sobre los ingresos íntegros satisfechos, con
  # excepción de las subvenciones corrientes y de capital y de las indemnizaciones. El art. 95.6
  # no excluye esas partidas.
  input current_and_capital_subsidies content money
  input compensation_payments content money
  # Art. 95.6.3.º: no procede la retención cuando el contribuyente comunica al pagador que
  # determina el rendimiento neto por el método de estimación directa.
  input taxpayer_communicated_direct_estimation_to_payer content boolean
  internal subsidies_and_compensations_excluded content boolean
  internal subsidies_and_compensations_amount content money
  internal direct_estimation_communication_applies content boolean
  output withholding_base content money
  output retention_required content boolean
  output withholding_amount content money
```
