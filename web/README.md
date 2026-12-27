# Interfaz local de Quod para particulares y autónomos

Servidor HTTP y página autocontenida, sin dependencias externas. Desde la raíz del repositorio:

```bash
LD_LIBRARY_PATH= nix develop --command python3 web/server.py --port 8765
```

Abre `http://127.0.0.1:8765`. La API usa `engine.vertical_irpf` y el puente C; si las bibliotecas
Catala C no están disponibles, ejecuta la misma cadena con el backend Python. La optimización usa
`engine.particulares_optimizer` y se mantiene en modo de simulación, con `validado_aeat = 0`.

`POST /api/evaluate` acepta un objeto JSON con `territory`, `birth_date` (`AAAA-MM-DD`), `salary`,
`social_security`, `movable_income`, `rental_income`, `capital_gains`, `pension_contribution`,
`mortgage_pre2013` y `donations`, todos los importes en euros enteros. `capital_gains` debe ser cero
en esta interfaz inicial: el motor exige los hechos de la operación para aplicar los arts. 33–37 y
no calcula una ganancia a partir de un importe aislado. El objeto opcional `spouse` admite
`birth_date`, `salary` y `social_security`.

`POST /api/optimize` admite el mismo perfil y `liquidity` (euros enteros). Opcionalmente acepta
`enabled_levers`, una lista de palancas de `engine/levers.py`; si se omite, evalúa aportaciones a
planes de pensiones. Las ocho palancas conocidas son `pension_plan_contribution`,
`pre2013_mortgage_amortization`, `joint_filing`, `minimum_allocation`, `flexible_compensation`,
`reinvestment_exemption`, `loss_compensation_choice` y `tax_loss_harvesting`. Cada una exige los
hechos habilitantes correspondientes; el optimizador devuelve un error explícito si faltan. El
informe incluye baseline, óptimo, ahorro, coste de caja y comparación de las casillas 0570 y 0571.

`GET /api/health` y `GET /api/territories` publican las 15 CCAA de régimen común, incluidas Illes
Balears y La Rioja. Solo los territorios forales quedan fuera. `validado_aeat` permanece
en falso para la ruta 2026; `validado_aeat_count` y `validado_aeat_modules` se leen de `docs/COVERAGE.md`.
`solve_in_production` conserva su bloqueo de cobertura.

`POST /api/compare-filing` compara cónyuges A y B con perfil individual y CCAA por persona:

```bash
curl -s http://127.0.0.1:8765/api/compare-filing -H 'Content-Type: application/json' -d '{"spouse_a":{"territory":"MD","birth_date":"1985-06-15","salary":42000,"social_security":2700},"spouse_b":{"territory":"MD","birth_date":"1986-08-20","salary":18000,"social_security":1200}}'
```

La respuesta incluye ambas cuotas agregadas, modalidad recomendada y ahorro en céntimos y euros
(los importes `*_euros` son cadenas con dos decimales para conservar los céntimos exactamente).

`POST /api/import-modelo100` recibe casillas expresadas en euros, tanto como JSON de datos fiscales
(`casillas`) como texto pegado en `text`. Solo las casillas inequívocas de
entrada se convierten en hechos; la respuesta señala qué casillas se contrastan, los datos ausentes
y las casillas fuera de alcance:

```bash
curl -s http://127.0.0.1:8765/api/import-modelo100 -H 'Content-Type: application/json' -d '{"territory":"MD","exercise":2025,"birth_date":"1985-06-15","casillas":{"0003":"42000,00","0013":"2700,00","0670":"5000,00","0524":"80,00"}}'
```

`POST /api/review-past-return` consume cuotas en céntimos y fechas ISO. El tipo de demora opcional
se pasa como tasa decimal anual. Para la reducción del 25 % del art. 27.5 se pueden indicar los
booleanos `surcharge_paid_within_voluntary_period` y `tax_paid_within_voluntary_period` (o
`instalment_granted_with_guarantee`); la prescripción, el recargo y los intereses se calculan con
los scopes Catala LGT disponibles:

```bash
curl -s http://127.0.0.1:8765/api/review-past-return -H 'Content-Type: application/json' -d '{"exercise":2022,"voluntary_deadline":"2023-06-30","review_date":"2024-01-15","declared_tax_cents":1000000,"recomputed_tax_cents":1100000,"interest_rate":"0.040625"}'
```

`POST /api/review-past-returns` acepta `returns`, una lista de objetos con la misma estructura que
`/api/review-past-return`, y agrega devoluciones potenciales y coste de regularizaciones para los
ejercicios seleccionados. Ambos endpoints exponen prescripción, recargo, intereses y la referencia
de la rectificación del art. 120.3 LGT cuando el resultado es favorable.

Las verticales integradas admiten JSON con importes en céntimos (salvo los endpoints particulares
existentes, cuyos perfiles usan euros enteros). El campo `backend` identifica `c` o `python`; las
respuestas nuevas incluyen `validado_aeat: false` y `validation_notice`.

## Autónomos · Fase 2

La pestaña **Autónomos (Fase 2)** acepta importes en euros enteros y permite elegir estimación
directa normal/simplificada, residencia en una de las 15 CCAA de régimen común, actividad profesional,
retenciones, datos RETA, cuota reducida, prorrata declarada y datos trimestrales de IVA. Los botones de ejemplo cargan
un profesional con retención, comercio sin retención y alta nueva con cuota reducida.

`POST /api/autonomos/evaluate` devuelve actividad neta, estado de IRPF estatal/autonómico, Modelo 130,
RETA (tramo paramétrico, cuota provisional, regularización anual) e IVA 303 con casillas disponibles.
Importes de entrada normales son euros; también se aceptan los campos explícitos `*_cents` como
céntimos. El bloque opcional `irpf.professional_withholding` aporta los hechos del art. 95.1 RIRPF;
si falta, la respuesta deja la cuota IRPF como `unavailable` en vez de inferirla.

`POST /api/autonomos/plan` compara estimación directa simplificada y normal, cuota reducida frente a
régimen general y el efecto del pago Modelo 130 en caja. Acepta `pension_plan_contribution` en euros.
`POST /api/autonomos/import` acepta `data`, `modelo130` y `modelo303` como objetos JSON; adapta las
casillas de resumen y devuelve la misma evaluación. El resultado anual del IVA se marca como no
disponible hasta recibir los cuatro períodos; no se presenta el trimestre como total anual.

La cadena RETA sigue usando los parámetros sintéticos definidos por `engine/vertical_autonomos.py`;
no son tablas oficiales 2026. La liquidación de IVA presenta las casillas producidas por los scopes
conectados y deja el resto como `null`/gaps. El estado de verificación se publica módulo a módulo y
`validado_aeat` permanece falso.

```bash
curl -s http://127.0.0.1:8765/api/autonomos/evaluate -H 'Content-Type: application/json' -d '{"territory":"GA","estimation_method":"simplified","gross_business_income":52000,"deductible_business_expenses":14000,"net_income_before_provisions":38000,"quarter_net_income":9500,"iva_sales_taxable_base":13000,"iva_deductible_vat":1900,"iva_rate_bps":2100,"professional_activity":true,"irpf":{"birth_date":"1985-06-15","professional_withholding":{"start_up_tax_period_index":5,"activity_exercised_in_year_before_start":true,"start_up_conditions_communicated_to_payer":false,"four_supports_seven_percent":false}}}'
```

```bash
curl -s http://127.0.0.1:8765/api/historical-irpf -H 'Content-Type: application/json' -d '{"tax_year":2022,"region":"MD","gross_employment_cents":4200000,"social_security_cents":270000}'
curl -s http://127.0.0.1:8765/api/autonomos -H 'Content-Type: application/json' -d '{"case_id":"ejemplo","gross_business_income_cents":3600000,"net_income_before_provisions_cents":6000000,"quarter_net_income_cents":1000000}'
curl -s http://127.0.0.1:8765/api/iva303 -H 'Content-Type: application/json' -d '{"row":{"id":"ejemplo","inputs":{"scope":"vat_quarter","quarter":1,"rate_bps":2100,"sales":[100000],"intra_eu":[],"domestic_purchases":[50000],"imports":0,"surcharge_subset":0,"carry":0,"apply_credit":false},"boxes":{"accrued":21000,"deductible":10500}}}'
curl -s http://127.0.0.1:8765/api/socios-sl -H 'Content-Type: application/json' -d '{"salary_cents":3000000,"case":{"annual_profit_before_salary_cents":8000000,"share_capital_cents":300000,"legal_reserve_balance_cents":60000,"net_assets_cents":8000000,"prior_year_losses_cents":0,"freely_disposable_reserves_cents":0,"research_and_development_assets_cents":0,"participation_share":"1","effective_control_family_holds_half":false,"effective_control_presumptions_rebutted":false,"effective_control_admin_proves":false,"is_director":false,"remuneration_system_set_in_bylaws":true,"annual_director_remuneration_maximum_cents":8000000,"net_turnover_previous_period_cents":10000000}}'
curl -s http://127.0.0.1:8765/api/patrimonio -H 'Content-Type: application/json' -d '{"assets_cents":800000000}'
curl -s http://127.0.0.1:8765/api/donaciones -H 'Content-Type: application/json' -d '{"amount_cents":1000000,"region":"state"}'
```

Endpoints: `GET /`, `GET /api/health`, `GET /api/territories`, `POST /api/evaluate`,
`POST /api/optimize`, `POST /api/compare-filing`, `POST /api/import-modelo100`,
`POST /api/review-past-return`, `POST /api/historical-irpf`, `POST /api/autonomos`,
`POST /api/autonomos/evaluate`, `POST /api/autonomos/plan`, `POST /api/autonomos/import`,
`POST /api/review-past-returns`,
`POST /api/iva303`, `POST /api/socios-sl`, `POST /api/patrimonio` y `POST /api/donaciones`.
