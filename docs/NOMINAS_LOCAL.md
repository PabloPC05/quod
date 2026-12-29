# Nóminas locales del Régimen General en 2026

El motor calcula un mes completo de salario dinerario por trabajador en el régimen 0111.
Devuelve importes enteros en céntimos de euro. Un punto básico (pb) representa 0,01 %.
Los ejemplos son sintéticos. Los borradores requieren revisión y validación del cliente.

## Preparación

Desde la raíz del repositorio se pueden compilar solo los dos paquetes necesarios y ejecutar la prueba de integración.

```bash
nix develop --command scripts/clerk_slot.sh clerk build lgss_2026 lirpf_2026
nix develop --command pytest tests/engine/test_payroll.py -q
```

## Nómina de enero

```python
from engine.payroll import (
    aggregate_model_111, build_cra_siltra_draft, calculate_monthly_payroll,
    write_cra_siltra_draft,
)

enero = dict(
    employee_naf="280000000001", period_yyyymm="202601",
    base_salary_cents=180_000, supplements_cents=20_000,
    annual_extra_pay_cents=360_000, prorated_extra_pay=False, extra_pay_paid_cents=0,
    contribution_group=5, contract_type="indefinido",
    professional_rate_bps=150, irpf_rate_bps=1500,
)
nomina = calculate_monthly_payroll(**enero)
assert nomina["common_base_cents"] == nomina["professional_base_cents"] == 230_000
assert nomina["gross_cents"] == 200_000
assert nomina["net_cents"] == 155_050
assert nomina["employer_cost_cents"] == 273_945
```

La prima de accidentes de trabajo y enfermedades profesionales (AT/EP) es obligatoria.
El pagador aporta la que corresponde a su actividad u ocupación. El 1,50 % del ejemplo
solo sirve para reproducirlo. El contrato admite `indefinido` y `temporal` ordinarios.

- `annual_extra_pay_cents` suma las extras del año. Si se prorratean, usar
  `prorated_extra_pay=True`. Si se pagan aparte, indicar en `extra_pay_paid_cents`
  solo el pago extraordinario de ese mes. La base incorpora siempre la prorrata.
- El bruto incluye el dinero que se abona ese mes. El líquido descuenta la cuota obrera
  y la retención del bruto. El coste mensual suma bruto y cuota empresarial, sin
  provisionar extras pendientes. El desglose de cada parte incluye CC, AT/EP, desempleo,
  FOGASA, formación profesional, MEI y solidaridad.
- El grupo va de 1 a 11. Para los grupos 8 a 11 se presupone la
  [opción de cotización mensual comunicada a la TGSS](https://www.seg-social.es/wps/portal/wss/internet/InformacionUtil/5300/3827/a1edd772-8088-45f9-9b84-551dfe0a893d?changeLanguage=es).
  Se excluyen la modalidad diaria, jornada parcial, altas o bajas durante el mes,
  contratos con recargos o tipos especiales, pluriempleo, horas extra, incapacidades,
  bonificaciones, retribución en especie y conceptos excluidos de cotización o de IRPF.
- `irpf_rate_bps` es el tipo ya determinado por el pagador, incluido el cero. Para
  estimarlo, omitirlo y enviar `irpf_estimate` con los datos anuales ya determinados
  de los arts. 83 y 84 RIRPF, como en este ejemplo.

```python
estimacion = dict(enero)
del estimacion["irpf_rate_bps"]
estimacion["irpf_estimate"] = dict(
    total_remuneration_cents=3_000_000,
    withholding_rate_base_cents=2_600_000,
    personal_and_family_allowance_for_withholding_rate_cents=555_000,
    taxpayer_situation="OtherSituations",
    descendants_entitled_to_allowance=0,
    contract_under_one_year=False,
)
assert calculate_monthly_payroll(**estimacion)["irpf_rate_bps"] == 1637
```

La estimación usa `Withholdings.WithholdingExclusionLimit` y
`Withholdings.EmploymentWithholdingRate`. Para contratos inferiores a un año se
omite el límite excluyente y se comunica el supuesto de tipo mínimo. El pagador
distingue la duración del contrato de su carácter temporal. La estimación excluye
regularizaciones, vivienda, anualidades judiciales, Ceuta y Melilla y relaciones
especiales. El tipo resultante se aplica al bruto del mes en una escala de un tramo
de `lirpf_2026`.

## Lote y fichero CRA

```python
febrero = calculate_monthly_payroll(**(enero | {"period_yyyymm": "202602"}))
resumen = aggregate_model_111([nomina, febrero])
assert resumen["boxes"]["01"] == 1
assert resumen["boxes"]["02"] == 400_000
assert resumen["boxes"]["03"] == 60_000
borrador = build_cra_siltra_draft("28000000001", "202601", [nomina])
assert borrador["workers"][0]["concepts"] == {"0001": 200_000, "0004": 30_000}
```

El lote exige NAF de 12 dígitos y período AAAAMM en cada nómina. Un NAF identifica
a un único perceptor durante todo el trimestre. Usar un solo pagador y un único
registro consolidado por persona y mes. Se rechazan duplicados, trimestres mezclados
y lotes vacíos. Los períodos devueltos identifican los meses aportados. Corresponde
al cliente verificar que ha incluido todos los pagos del período declarado.

Según las [instrucciones del Modelo 111 de la AEAT](https://sede.agenciatributaria.gob.es/Sede/todas-gestiones/impuestos-tasas/pagos-cuenta/modelo-111-reten_____moniales-imputaciones-renta-autoliquidacion_/instrucciones.html),
las casillas 01, 02 y 03 recogen perceptores, bruto dinerario y retenciones.
Las casillas 28, 29 y 30 presuponen que solo hay esos rendimientos y que la
autoliquidación es ordinaria. La casilla 29 vale cero.

El [manual de la TGSS](https://www.seg-social.es/descarga/va/188863) asigna al CRA 0004
la prorrata mensual incluso si la extra se paga aparte. El CRA 0001 agrupa el salario
base y los complementos ordinarios sin código específico. Solo se generan comunicaciones
iniciales de conceptos incluidos (I). Para cada CCC de 11 dígitos y mes se prepara
un borrador. Los identificadores se validan por formato y provincia. El cliente debe
verificar titularidad, dígitos de control y autorización.

Para guardar un borrador revisado se debe llamar explícitamente a la función local.
El autorizado aporta su número RED de ocho dígitos y el identificador y versión de
proceso de cinco caracteres de su instalación (`WS` y tres cifras). El fichero
debe tener nombre de uno a ocho caracteres alfanuméricos en mayúsculas y extensión
`.CRA`. El directorio debe existir.

```python
from pathlib import Path

def guardar_revisado(autorizacion, version_proceso):
    write_cra_siltra_draft(
        Path("ENE26.CRA"), borrador, red_authorization=autorizacion,
        process_version=version_proceso, confirmed=True,
    )
```

La escritura es atómica, con permisos `0600` y sin reemplazar destinos existentes.
Se aplica el [diseño CRA 1.2](https://www.seg-social.es/descarga/es/214731) con
segmentos ETI, DDE, TRB y CRE de 70 bytes y terminadores CRLF según los
[formatos comunes de RED](https://www.seg-social.es/descarga/es/214699). Consultar
la [versión implantada](https://www.seg-social.es/wps/portal/wss/internet/InformacionUtil/5300/1889/39740/3383/3387)
antes de validar en SILTRA. Las pruebas verifican el formato local. La validación en
SILTRA y el envío corresponden al cliente.

## API y evidencia

El router se monta explícitamente sobre la aplicación autenticada del cliente.
La aplicación predeterminada de Quod todavía no lo registra.

```python
from fastapi import Security
from engine.api import create_app
from engine.api.auth import api_key
from engine.api.routes_payroll import router

app = create_app()
app.include_router(router, dependencies=[Security(api_key)])
```

- `POST /v1/nominas/calcular` acepta como JSON los campos de `enero`. El NAF y
  el período son opcionales para un cálculo individual.
- `POST /v1/nominas/lote-trimestre` acepta el CCC en `company_ccc` y la lista de
  entradas mensuales identificadas en `payrolls`. Recalcula las nóminas y devuelve
  `model_111`, `cra_siltra` por mes y `trace` conjunta. La API solo opera en memoria.
  Los datos incoherentes dan HTTP 422 y la ausencia del backend da HTTP 503.

En ambas rutas, `trace` identifica módulo, scope, llamadas, ruta de fuente, SHA-256
y estado leído de `docs/COVERAGE.md`. El estado corresponde a cada módulo.
El conjunto de la nómina y los parámetros del pagador requieren contraste adicional.

Los parámetros de 2026 proceden de la [Orden PJC/297/2026, arts. 1 a 4, 16, 17 y 33](https://www.boe.es/buscar/act.php?id=BOE-A-2026-7296)
y del [Real Decreto 126/2026](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-3815).
En `lgss_2026`, `SsGeneralRegimeComputableRemuneration` calcula la remuneración y,
en una segunda ejecución sin salario ordinario, la prorrata. Los scopes de mínimo y
base aplican separadamente los topes de CC y AT/EP. Cada concepto usa
`SsGeneralRegimeContributionQuota` con un único tipo por parte. El MEI se identifica
en el desglose como un segundo tipo independiente sobre la base de CC, ya que el
enumerado carece de una variante MEI. La solidaridad usa dos escalas de
`Fiscal_math.ProgressiveScale` del paquete LGSS sobre la remuneración sin topar.
