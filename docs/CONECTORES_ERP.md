# Conectores locales de Facturae y libros CSV

Los conectores leen documentos aportados por el usuario. Trabajan sin red, credenciales,
IA ni acceso al ERP. Los ejemplos y pruebas son sintéticos. La compatibilidad se define
por las columnas y los formatos descritos aquí. Cada ERP permite personalizar sus informes.

## Facturae

`parse_facturae(xml)` acepta texto o bytes UTF-8 de una factura en EUR en
[Facturae 3.2, 3.2.1 o 3.2.2](https://www.facturae.gob.es/formato/ultima-version).
Comprueba la versión y, si figura, el espacio de nombres. Lee los hijos directos
de la factura y las partes. Rechaza DTD y declaraciones de entidades antes de
analizar el XML. Admite firma XAdES embebida sin verificarla ni resolver referencias.
La validación cubre los campos importados. Quedan fuera la validación XSD completa,
la comprobación del NIF y la autenticidad del documento.

El resultado contiene `schema_version`, `invoice_number`, `series` (vacía si falta),
`issue_date` en ISO, `issuer_nif`, `issuer_name`, `recipient_nif`, `recipient_name`,
`tax_base_cents`, `vat_rate_bps`, `vat_cents`, `withholding_cents`, `total_cents`,
`vat_breakdown` y `warnings`. Cada grupo de IVA reúne base, tipo y cuota. Un 21 %
se expresa como 2100 puntos básicos. Con varios tipos, `vat_rate_bps` es nulo en la
cabecera y cada grupo conserva su propio tipo.

Se utilizan los campos de [impuestos y totales del formato oficial](https://www.facturae.gob.es/content/dam/facturae/formato/versiones/Esquema_castellano_v3_2_x_06_06_2017_unificado.pdf#page=35).
Se admite IVA (01) y retención de IRPF (04), sin recargo de equivalencia.
Los importes deben ser no negativos y representables en céntimos exactos.
Se admiten ceros decimales adicionales. Se contrasta cada cuota con su base y tipo,
el desglose con los totales y el total con la base más IVA menos retenciones.
Una diferencia de un céntimo solo pasa si las bases por tipo de las líneas coinciden
y la suma de sus importes con cuotas redondeadas reproduce el total. Se conserva
el importe original y se emite un aviso en `warnings`. Cualquier otro descuadre
produce `ValueError`.

```python
from pathlib import Path
from engine.accounting import Ledger
from engine.accounting.importers import parse_facturae, record_invoice

factura = parse_facturae(Path("factura.xml").read_bytes())
with Ledger("contabilidad.sqlite3") as libro:
    asiento = record_invoice(libro, factura, "emitida")
```

El adaptador usa `Ledger.invoice` con la referencia `serie/número` o el número solo.
La contraparte es el destinatario en emitidas y el emisor en recibidas. El diario
actual admite una base positiva, total positivo y un solo tipo de IVA por factura
(0, 4, 10 o 21 %). Rechaza la persistencia de documentos multitipo y de totales con
diferencia por redondeo para evitar alterar la identidad o las cifras de la factura.
Se aplican las cuentas predeterminadas del diario, 705 en emitidas y 629 en recibidas.

## Exportaciones CSV

`import_erp_csv(data, kind=..., source_hint="auto")` acepta texto o bytes. Prueba
UTF-8 con o sin BOM y después ISO-8859-1 si no hay BOM. Selecciona el único
delimitador entre punto y coma y coma que permite reconocer una cabecera completa
sin campos canónicos duplicados. Admite comillas CSV. Con delimitador coma,
entrecomilla las cifras que incluyan comas. Admite `1.234,56`, `1234.56` y
`1,234.56`. Rechaza cifras ambiguas como `1.234` y exponentes. Se presupone EUR
si falta la columna de moneda. Fechas ISO o día/mes/año con barras o guiones.

Elige `facturas_emitidas`, `facturas_recibidas` o `sumas_y_saldos` en `kind`.
El origen `auto` combina los alias conocidos. Un origen explícito limita la
selección a sus alias y los comunes. La tabla muestra una cabecera compatible por origen.

| Origen | Cabecera |
| --- | --- |
| `facturascripts` | `Código;Fecha;CIFNIF;Neto;TotalIVA;TotalIRPF;Total` |
| `odoo` | `Number,Invoice/Bill Date,Partner,Untaxed Amount,Taxes,Total,Currency` |
| `holded` | `Nº Documento;Fecha;Contacto;Subtotal;IVA %;IVA;Total` |
| `a3` | `Nº Fra.;F. factura;NIF;Base Imp.;% IVA;Cuota IVA;Total` |
| Excel genérico | `Serie;Número;Fecha;Proveedor;NIF;Base imponible;Tipo IVA;Cuota IVA;IRPF;Total` |
| Balance de cualquier origen | `Subcuenta;Descripción;Debe;Haber;Saldo` o `Account Code,Debit,Credit,Balance` |

Exporta una fila por factura con número, fecha, NIF o nombre de contraparte,
base, cuota de IVA y total. El NIF tiene preferencia. La retención es un importe
positivo que se resta del total bruto. Sin retención se usa cero. La columna de
impuestos debe contener exclusivamente IVA. Si falta el porcentaje, se exige que
un único tipo del diario reproduzca la cuota. No se descomponen importes que mezclen
varios impuestos. Se rechazan duplicados según las claves del diario.

Para balances, exporta una fila por cuenta del [PGC admitido](../engine/accounting/pgc_es.py)
o subcuenta, con debe y haber. Un lado vacío equivale a cero. Si se suministran
saldos, se contrastan con debe menos haber o con sus componentes deudor y acreedor.
Excluye subtotales y filas de resumen.

El informe incluye el delimitador, `records` e `imported_lines` en el mismo orden,
`rejected` con `line` y `error`, `totals` sobre las filas aceptadas y `balanced`.
Las líneas físicas empiezan en 1, incluida la cabecera. Los errores de cabecera
invalidan el fichero. Un lote vacío, con rechazos o con diferencia entre debe y
haber queda marcado como incompleto. La lectura no escribe en el diario.

```python
from pathlib import Path
from engine.accounting import Ledger
from engine.accounting.importers import balance_postings, import_erp_csv

informe = import_erp_csv(Path("compras.csv").read_bytes(), kind="facturas_recibidas")
if not informe["balanced"]:
    raise ValueError(informe["rejected"])
with Ledger("contabilidad.sqlite3") as libro:
    for fila in informe["records"]:
        libro.invoice(**fila)  # Una transacción independiente por factura.

balance = import_erp_csv(Path("apertura.csv").read_bytes(), kind="sumas_y_saldos")
with Ledger("apertura.sqlite3") as libro:
    libro.post("2026-01-01", "Apertura", balance_postings(balance))
```

El asiento de balance conserva ambos lados por cuenta. Solo las facturas alimentan
los libros de facturas y el puente a los borradores parciales 303 y 130 de 2026.

## Router FastAPI

El módulo exporta un router independiente. Para montarlo en una instancia de Quod
que ya tenga autenticación y `work_root` configurados, usa este registro.

```python
from fastapi import Security
from engine.api.auth import api_key
from engine.api.routes_importers import router

app.include_router(router, dependencies=[Security(api_key)])
```

Ambas rutas reciben JSON con el documento como texto Unicode de hasta 8 200 000
caracteres. Los errores del documento XML, cabecera CSV o petición devuelven 422.
Los errores por fila se incluyen en el informe CSV con HTTP 200.

- `POST /v1/importar/facturae` recibe `{"xml":"…","direction":"emitida","persistir":false}`.
  Admite también `recibida`. Devuelve `invoice`, `direction` y `entry_id`. Sin
  `persistir: true`, el identificador es nulo y no se abre SQLite. Al guardar se
  usa `contabilidad.sqlite3` bajo `app.state.work_root`. El campo opcional `db_path`
  admite un fichero directamente en ese directorio con nombre alfanumérico, guiones
  o guiones bajos y extensión `.db`, `.sqlite` o `.sqlite3`. La falta de directorio
  configurado o un libro inaccesible produce 503.
- `POST /v1/importar/erp-csv` devuelve el informe de previsualización. Este ejemplo envía un balance.

```json
{"csv":"Cuenta;Debe;Haber\n572;100;0\n100;0;100","kind":"sumas_y_saldos","source_hint":"auto"}
```

## Verificación

```bash
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk build
nix develop --command pytest tests/engine/test_erp_importers.py -q
python3 scripts/check_repo.py
```

La primera orden prepara los paquetes Python de Catala. Sin ellos se omite la prueba
del puente. Con ellos se verifican casillas de ambos modelos a partir de una venta
Facturae y una compra CSV registradas en SQLite.
