# Contabilidad local de Quod

El diario, los libros y la conciliación se ejecutan en el equipo del titular con la
biblioteca estándar de Python y SQLite. No necesitan credenciales bancarias ni conexiones
a terceros. Los cálculos de impuestos requieren los módulos Python generados por Catala.
El resultado es un **borrador parcial para revisión**, sin presentación ni certificación
de los libros ante la AEAT.

## Inicio desde el repositorio

Usa un directorio privado, fuera del repositorio y distinto por titular. El fichero de
SQLite se crea con permisos `0600`. Se rechazan enlaces simbólicos en el fichero y
ficheros con varios enlaces o de otro propietario. El contenido permanece en claro.
Protege también el directorio, el disco, las copias y cualquier exportación.

```bash
nix develop
scripts/clerk_slot.sh clerk build
pytest tests/engine/test_accounting.py -q
```

```python
from pathlib import Path
from engine.accounting import Ledger, Posting
from engine.accounting.bridge_tax import quarter_drafts
from engine.accounting.norma43 import reconcile

root = Path.home() / ".quod-actividad"
root.mkdir(mode=0o700, exist_ok=True)
with Ledger(root / "contabilidad.sqlite3") as libro:
    libro.post("2026-01-01", "Apertura", [
        Posting("572", debit=200_000), Posting("102", credit=200_000),
    ])
    libro.invoice("2026-03-31", "emitida", "2026/F1", "Cliente C1",
                  base_cents=100_000, rate_bps=2100, vat_cents=21_000,
                  withheld_cents=15_000)
    libro.invoice("2026-03-31", "recibida", "P1", "Proveedor P1",
                  base_cents=20_000, rate_bps=1000, vat_cents=2_000, code="623")
    print(libro.book("emitidas"))
    print(libro.trial_balance("2026-01-01", "2026-03-31"))
    print(libro.profit_loss())
    print(quarter_drafts(libro, year=2026, quarter=1,
                         prior_year_net_income_cents=2_000_000))
    # reconcile(libro, Path("banco.n43").read_bytes(), window_days=7)
    print(libro.beancount())
```

Ejecuta el ejemplo una vez sobre un libro nuevo. Una factura duplicada se rechaza.
Los asientos manuales y las importaciones son acumulativos. En el ejemplo, la PyG da
80 000 céntimos, el 303 da 19 000 y el ingreso del 130 da 1 000 con los supuestos indicados.

## Diario, cuatro libros y formatos

- Cada apunte lleva una cuenta, un debe o un haber positivo. Se rechazan los asientos
  vacíos o descuadrados, los importes fraccionarios, booleanos o negativos y las fechas
  inexistentes. La fecha es `AAAA-MM-DD`. La unidad interna es el céntimo de euro.
- El [cuadro PGC](https://www.boe.es/eli/es/rd/2007/11/16/1514) es un subconjunto
  de los grupos 1 a 7. Admite las raíces del catálogo y sus subcuentas de hasta 12
  dígitos en total. Se conservan los códigos numéricos de los planes españoles de Odoo
  y [OCA/l10n-spain](https://github.com/OCA/l10n-spain) dentro de ese subconjunto.
  La naturaleza indica el lado habitual del saldo. Un abono en bancos es válido.
  `trial_balance` devuelve por cuenta las sumas y el saldo firmado debe menos haber
  del intervalo inclusivo. La PyG simplificada toma los movimientos de los grupos 6 y 7
  antes de regularización.
- `book("emitidas")` y `book("recibidas")` comparten transacción con su asiento. Indica
  en `party` un identificador estable de la contraparte. Usa una numeración con serie y
  ejercicio para evitar colisiones. Las ventas usan 430, 700/705 y 477, con retenciones
  en 473. Las compras usan 400/410, 600 o servicios 62 y 472, con retenciones en 4751.
  Se registran base, tipo en puntos básicos, cuota documental y retención en céntimos.
  Cada factura admite un tipo. El 303 contrasta la cuota con Catala y rechaza diferencias.
- Para `book("bienes_inversion")`, registra una recibida con `code="217"`,
  `asset="Ordenador"` e `in_service="2026-02-01"`. El alta usa 523 y conserva el
  identificador devuelto por `invoice`. `depreciate(id, "2026-03-31", 5000)` registra
  una cuota indicada por el usuario en 681 contra 281. Se comprueba la puesta en
  servicio y el límite de coste. El libro muestra la amortización acumulada.
- `fund("2026-02-01", "suplido", "Cliente C1", "Justificante 1", 500)` añade un
  movimiento a `book("provisiones_suplidos")`. También admite `"provision"`. Este
  registro auxiliar no genera automáticamente asientos ni ingresos o gastos fiscales.
- `import_csv(fecha, texto)` importa las **sumas en euros** en un único asiento.
  Exporta desde FacturaScripts, Odoo o Excel una tabla plana con una fila por cuenta,
  sin jerarquías, subtotales ni total general. Se admiten `Cuenta;Debe;Haber`,
  `codcuenta;debe;haber`, `Account,Debit,Credit`, tabuladores, BOM y columnas
  adicionales. Una celda de importe vacía equivale a cero. Son válidos `1234.56`,
  `1234,56` y `1.234,56`. Una columna de saldo adicional se ignora. Ejemplo
  reproducible en un libro vacío.

  ```csv
  Cuenta;Debe;Haber
  572001;1.234,56;2,00
  100;0;1232,56
  ```

- `beancount()` devuelve texto UTF-8 al codificarlo, con aperturas, cuentas como
  `Assets:PGC572`, enlaces `^asiento-…` y apuntes firmados en EUR. Puede verificarse
  externamente con `bean-check diario.beancount`.

## Conciliación con efectos contables

`parse_norma43` acepta texto o bytes Latin-1 del [Cuaderno 43, anexo 1](https://downloads-cdn.tryton.org/standards/aeb43-es.pdf).
Se admiten varias cuentas EUR, registros de 80 posiciones separados por LF o CRLF,
fechas del siglo XXI, registros 11, 22, hasta cinco 23 consecutivos, 33 y 88.
Se comprueban las fechas de operación y valor, el periodo de la operación, signo,
recuentos, importes, saldo inicial y final, cuenta, divisa y número de registros
excepto el propio 88. Un registro desconocido, incluido el 24 de equivalencia de divisa,
impide aplicar el fichero completo.

`reconcile` busca facturas abiertas por total neto exacto y distancia absoluta en
días naturales entre la fecha de operación y la de factura. Los abonos se comparan
con emitidas y los cargos con recibidas. Solo se contabiliza un cobro o pago contra
572 cuando ambos extremos tienen una única coincidencia. El diario agrupa las cuentas
bancarias en 572. La respuesta incluye el estado de cada movimiento.

| Estado | Consecuencia |
| --- | --- |
| `conciliado` | Nuevo asiento y cierre de la factura en la misma transacción. |
| `dudoso` | Varias facturas o movimientos posibles. Revisión humana sin asiento. |
| `sin_coincidencia` | Sin candidato, incluidos pagos parciales. |
| `ya_conciliado` | Cuenta y registro 22 idénticos a un movimiento ya aplicado. |

La huella de repetición excluye el concepto 23. Dos apuntes bancarios indistinguibles
por su 22 requieren revisión. Si el banco altera las referencias entre descargas,
comprueba el solapamiento antes de importar.

## Borradores y trazabilidad

El puente se limita al ejercicio 2026, operaciones interiores, régimen general,
deducción íntegra, una actividad en estimación directa y territorio común. Se presupone que los bienes marcados como inversión también tienen esa calificación
a efectos de IVA. Se usan las fechas registradas como periodo de devengo y deducción. El diario manual, el
balance importado y las provisiones o suplidos no alimentan los modelos. Revisa
por separado nóminas, cotizaciones, gastos con deducibilidad parcial, rectificativas,
operaciones exteriores, regímenes especiales, saldos a compensar y deducciones personales.

- El 303 calcula por factura las cuotas al 0, 4, 10 o 21 % con `IvaTaxAmount` y
  liquida el trimestre mediante `IvaPeriodSettlement`. Se separan compras corrientes
  y [bienes de inversión](https://sede.agenciatributaria.gob.es/Sede/iva/pre-303/2026/iva-deducible.html).
- El [130](https://sede.agenciatributaria.gob.es/Sede/impuestos-tasas/impuesto-sobre-renta-personas-fisicas/modelo-130-irpf______esionales-estimacion-directa-fraccionado_/instrucciones.html)
  agrega desde enero las bases de ventas, gastos corrientes, cuotas de amortización
  registradas y retenciones de emitidas. Ejecuta `DirectBusinessNetIncome` y
  `QuarterlyInstallmentsMod130`. Por defecto usa modalidad normal y actividad
  empresarial. Para simplificada usa `simplified=True`. Para profesionales indica
  `professional_activity=True` y `withheld_income_bps` como proporción de ingresos
  sujetos a retención el año anterior (7000 significa 70 %). Se presupone actividad
  ya iniciada. Se requiere el rendimiento neto del año previo y, desde el segundo
  trimestre, `previous_installments_cents` con el importe computable de la casilla 05.
  La casilla 19 queda vacía si el scope no determina ingreso positivo.
- `year_drafts(libro, year=2026, prior_year_net_income_cents=2000000,
  previous_installments_cents=(0, 1000, 3000, 4000))` devuelve cuatro borradores
  de cada modelo sobre una misma instantánea. Sustituye la tupla por las cuatro
  casillas 05 que correspondan a tus declaraciones.
- `entry_ids` permite localizar el origen de los datos. `books_sha256` cubre facturas
  y amortizaciones acumuladas, sin el estado de cobro. Cada `trace` identifica los
  scopes ejecutados, las fuentes y sus SHA-256. Para verificar `sha256`, retira ese
  campo y calcula SHA-256 del UTF-8 de `modelos_otros_export.canonical_json(informe)`.
  La huella comprueba reproducibilidad y carece de firma digital.

## Montaje HTTP desde el árbol de fuentes

El router se entrega separado. La aplicación principal todavía requiere registrarlo
y la distribución instalada requiere incluir `engine.accounting` entre sus paquetes.
Este montaje local utiliza la autenticación de la API de Quod y el directorio del ejemplo.

```python
from fastapi import Security
from engine.api import create_app
from engine.api.auth import api_key
from engine.api.routes_accounting import router

app = create_app(work_root=root)
app.include_router(router, dependencies=[Security(api_key)])
```

El servidor debe escuchar solo en loopback con `X-Quod-Token`. El servidor fija
`work_root/contabilidad.sqlite3`. Todas las operaciones son POST bajo
`/v1/contabilidad`. OpenAPI describe los cuerpos exactos y rechaza campos adicionales.

| Ruta | Entrada y efecto |
| --- | --- |
| `/asientos` | `day`, `description`, `postings` con `code` y `debit` o `credit`. Devuelve `entry_id`. |
| `/facturas` | Los argumentos de `invoice` en JSON. Devuelve `entry_id`. |
| `/norma43/conciliar` | Texto en `data` y `window_days` opcional (7 por defecto). Aplica coincidencias únicas. |
| `/beancount/exportar` | Sin cuerpo. Descarga de `diario.beancount`. |
| `/impuestos/trimestre` | Argumentos de `quarter_drafts` salvo el libro. Devuelve ambos borradores. |

Un dato inválido genera HTTP 422. Si falta el directorio, el libro no está disponible
o falta compilar Catala para el cálculo, la operación afectada devuelve 503.
