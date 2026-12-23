# Interfaz local de Quod para particulares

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

`POST /api/optimize` admite el mismo perfil y `liquidity` (euros enteros). Responde con baseline,
óptimo, ahorro y coste de caja cuando el certificado de la recomendación es verificable.

`GET /api/health` publica el estado de cobertura y las 13 CCAA soportadas. `validado_aeat` permanece
en falso mientras no cierre la Wave Gate; `solve_in_production` conserva su bloqueo de cobertura.

`POST /api/compare-filing` compara cónyuges A y B con perfil individual y CCAA por persona:

```bash
curl -s http://127.0.0.1:8765/api/compare-filing -H 'Content-Type: application/json' -d '{"spouse_a":{"territory":"MD","birth_date":"1985-06-15","salary":42000,"social_security":2700},"spouse_b":{"territory":"MD","birth_date":"1986-08-20","salary":18000,"social_security":1200}}'
```

La respuesta incluye ambas cuotas agregadas, modalidad recomendada y ahorro en céntimos y euros
(los importes `*_euros` son cadenas con dos decimales para conservar los céntimos exactamente).

`POST /api/import-modelo100` recibe casillas expresadas en euros. Solo las casillas inequívocas de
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

Endpoints: `GET /`, `GET /api/health`, `GET /api/territories`, `POST /api/evaluate`,
`POST /api/optimize`, `POST /api/compare-filing`, `POST /api/import-modelo100` y
`POST /api/review-past-return`.
