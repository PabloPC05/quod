# Contraste externo del Modelo 303 IVA 2026

La referencia es `paper/artifact/external_validation/ref_aeat_iva_2026.jsonl` del commit
`f2824b7e`, conservada byte a byte en `tests/golden_aeat/ref_aeat_iva_2026.jsonl`.
SHA-256: `da20fcb7b3ce732f65d1105edaac1ed39e45955ed85648435ae37151db1f2a6f`.
Los importes están en céntimos de euro. La implementación consume las entradas del caso, ejecuta
los scopes Catala disponibles y nunca pasa `row.boxes` al cálculo.

## Resultado

| Caso oficial | Magnitud de resultado | Esperado | Calculado por Catala | Estado |
| :--- | :--- | ---: | ---: | :--- |
| `vat-1-2026` | resultado tras compensar 300.000 céntimos | 328.800 | 328.800 | exacto |
| `vat-2-2026` | resultado firmado del período | -210.600 | -210.600 | exacto |
| `vat-3-2026` | resultado del período | 1.825.800 | 1.825.800 | exacto |
| `vat-4-2026` | resultado firmado del período | -222.600 | -222.600 | exacto |
| `vat-cafe-2026` | resultado trimestral simplificado | 331.017 | sin calcular | bloqueado por interfaz incompleta |

En `vat-1` a `vat-4`, todas las magnitudes descriptivas publicadas en `row.boxes` coinciden al
céntimo, no solo el resultado de la tabla. El cálculo usa `IvaTaxAmount` para ventas, adquisiciones
intracomunitarias, compras, importaciones y correcciones; `IvaRetailSurchargeAmount` para el
recargo; e `IvaPeriodSettlement` para la liquidación y la compensación. La fecha límite se obtiene
de `IvaSettlementFilingDeadline`.

Para `vat-cafe-2026`, las diez magnitudes oficiales son:

| Magnitud | Esperado (céntimos) | Calculado |
| :--- | ---: | :--- |
| `quarterly_payment` | 46.271 | sin calcular |
| `accrued` | 1.415.939 | sin calcular |
| `minimum` | 184.072 | sin calcular |
| `simplified` | 468.780 | sin calcular |
| `annual` | 469.830 | sin calcular |
| `q4_result` | 331.017 | sin calcular |
| `initial_modules` | 1.156.771 | sin calcular |
| `annual_input` | 947.159 | sin calcular |
| `flat_expense` | 14.159 | sin calcular |
| `advances` | -138.813 | sin calcular |

La discrepancia no es un resultado numérico de Catala: el caso no puede ejecutarse de extremo a
extremo con la interfaz compilada. `IvaSimplifiedAnnualSettlement` recibe
`accrued_vat_and_retail_surcharge_from_modules` y `minimum_amount_fixed_by_the_minister`, pero no
calcula la cuota de los módulos desde las unidades físicas. Tampoco hay en `src/iva/2026/` un
scope productor de los índices y parámetros ministeriales de la actividad `IAE 672.1`. Los importes
`initial_modules` y `minimum` de la referencia son resultados esperados y no se reutilizan como
entradas; hacerlo convertiría el contraste en circular. El caso, por tanto, no acredita validación
externa completa y debe seguir figurando como pendiente.

## Alcance de módulos integrados

`IvaPeriodSettlement` (W4-IVA-14) participa en los cuatro casos generales. Los scopes de W4-IVA-08
(ejercicio de deducción), W4-IVA-10 (prorrata) y W4-IVA-13 (devolución) existen, pero estos fixtures
no aportan las fechas de factura, porcentajes de prorrata ni una opción de devolución mensual
necesarios para invocarlos de forma fundamentada. W4-IVR-03 (agricultura) y W4-IVR-09 (criterio de
caja) tampoco se aplican a los escenarios generales declarados. No se suplen esos hechos con
valores inventados. La limitación de régimen simplificado es independiente de esos módulos.

La suite `tests/engine/test_vertical_iva_303_official.py` contrasta los cuatro casos generales con
Python y C cuando el `.so` está disponible, y comprueba que el caso simplificado conserva el bloqueo
explícito y no emite importes inferidos.
