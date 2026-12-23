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

Endpoints: `GET /`, `GET /api/territories`, `POST /api/evaluate` y `POST /api/optimize`.
