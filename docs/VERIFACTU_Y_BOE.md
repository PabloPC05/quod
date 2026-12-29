# Veri*Factu y ficheros de autoliquidación de 2026

Quod genera artefactos en el equipo del cliente. El código de facturación usa la biblioteca
estándar de Python. El 303, el 130 y el 202 requieren el backend Python de Catala. Ninguna
operación usa certificados, abre la URL del QR, firma ni presenta documentos.

El cliente debe revisar el resultado y validar la importación en la sede antes de firmar.
Las comprobaciones locales de formato no acreditan aceptación por la AEAT. El generador
aislado tampoco constituye un SIF completo. La modalidad VERI*FACTU requiere remisión
continuada de los registros y el emisor debe resolver la conservación, la gestión de errores
y las demás obligaciones aplicables en su sistema.

## Registros de facturación

El siguiente ejemplo usa datos de prueba. Cada instalación aporta los datos del productor
real, la versión, el identificador de instalación y los tres indicadores de uso del sistema.

```python
from engine.verifactu import Invoice, System, alta, anulacion, qr_url, record_xml, verify_chain

system = System("Productor", "A12345674", "Quod", "01", "1.0", "1", "S", "N", "N")
invoice = Invoice("Comercio SL", "Servicio", 10000, 2100, "Cliente", "12345678Z")
a = alta(issuer_nif="89890001K", number="A/1", issue_date="01-03-2026",
         generated_at="2026-03-01T10:00:00+01:00", invoice_type="F1",
         tax_cents=2100, total_cents=12100)
xml = record_xml(a, system=system, invoice=invoice)
url = qr_url(a)  # preproduccion. Para producción, qr_url(a, "produccion")
b = anulacion(issuer_nif=a.issuer_nif, number=a.number, issue_date=a.issue_date,
              generated_at="2026-03-01T10:01:00+01:00", previous=a)
cancel_xml = record_xml(b, system=system, previous=a)
assert verify_chain([a, b], expected_head=b.huella)
```

- El número incluye la serie. Las fechas y el huso los proporciona el llamante. Los importes
  son céntimos enteros y el tipo de IVA se expresa en puntos básicos. El QR se entrega como URL.
- La cadena usa SHA-256 de los campos oficiales en UTF-8. El primer registro lleva la
  huella anterior vacía. La anulación identifica la factura anulada y enlaza el último registro
  generado, que puede corresponder a otra factura. La huella admite F1–F3 y R1–R5.
- El XSD denomina a los elementos `RegistroAlta` y `RegistroAnulacion`, de tipos
  `RegistroFacturacionAltaType` y `RegistroFacturacionAnulacionType`. Se devuelve el elemento
  individual de SuministroInformacion. El perfil XML de alta cubre F1 con destinatario español
  y F2 sin destinatario, con una línea de IVA en régimen general S1 al 0, 4, 10 o 21 %.
  Comprueba que base, cuota e importe cuadran. Quedan fuera rectificativas, exenciones,
  varios tipos, recargos y otros conceptos adicionales.
- El cliente serializa las altas y anulaciones por emisor e instalación y conserva los registros.
  `verify_chain` admite registros o diccionarios completos desde el primero. Comprueba los
  campos incluidos en la huella y los enlaces. Para detectar un corte al final o una cadena
  recalculada se necesita una última huella de confianza, conservada por separado y pasada en
  `expected_head`. Los datos ajenos a la huella, como la descripción, requieren protección adicional.

## Ficheros de presentación

```bash
nix develop --command scripts/clerk_slot.sh clerk build lirpf_2026 iva_2026 lgss_2026 lis_2026
```

```python
from pathlib import Path
from engine.boe_exports import export_boe

args = dict(period="1T", nif="12345678Z", name="Muñoz Pérez", first_name="Ángela",
            developer_nif="A12345674",
            data=dict(quarter=1, rate_bps=2100, sales=[100000], domestic_purchases=[20000]))
preview = export_boe("303", **args)
# Tras la revisión y confirmación del cliente
result = export_boe("303", **args, path=Path("303.txt"), confirmed=True)
assert preview["sha256"] == result["sha256"]
```

`name` recoge los apellidos o la razón social y `first_name` el nombre de pila.
`developer_nif` identifica a la entidad desarrolladora y la versión de exportación es `0001`.
Se comprueba el formato de los NIF. El cliente verifica su titularidad y validez censal.
El fichero usa ASCII, mayúsculas sin diacríticos, posiciones fijas, blancos a la derecha,
ceros a la izquierda y `N` en la primera posición de un campo con signo negativo.
Los importes tienen dos decimales implícitos. Se rechazan desbordamientos y caracteres
no admitidos. No se añade BOM ni salto de línea.

La respuesta incluye `content`, `model`, `year`, `period`, `sha256`, `byte_length`,
`catala_trace`, `written` y `submitted=false`. La huella corresponde a los bytes del fichero.
La publicación exige `confirmed=True`, usa permisos `0600` y falla si el destino existe.
Las páginas van entre una cabecera de 328 bytes con AUX y un cierre de 18 bytes.

| Modelo y diseño AEAT | Periodos | Páginas del perfil en bytes | Fichero en bytes |
|---|---|---|---:|
| [303 v1.01](https://sede.agenciatributaria.gob.es/static_files/Sede/Disenyo_registro/DR_300_399/archivos_26/DR303e26v101.xlsx) | 1T–4T | 01 de 1581 y 03 de 1017 | 2944 |
| [130 v1.2](https://sede.agenciatributaria.gob.es/static_files/Sede/Disenyo_registro/DR_100_199/archivos/DR130e15v12.xls) | 1T–4T | 01 de 600 | 946 |
| [111](https://sede.agenciatributaria.gob.es/static_files/Sede/Disenyo_registro/DR_100_199/archivos/dr111e16v18.xls) | 1T–4T o 01–12 | 01 de 1000 | 1346 |
| [115 v1.3](https://sede.agenciatributaria.gob.es/static_files/Sede/Disenyo_registro/DR_100_199/archivos/DR115e15v13.xls) | 1T–4T o 01–12 | 01 de 500 | 846 |
| [202 v1.3](https://sede.agenciatributaria.gob.es/static_files/Sede/Disenyo_registro/DR_200_299/archivos_25/DR202e25.xlsx) | 1P–3P | 01 de 700 y 02 de 900 | 1946 |

### Perfiles de entrada de `data`

Solo se incluyen declaraciones ordinarias de 2026 en territorio común, sin complementarias,
rectificaciones, domiciliación o devolución bancaria. Al usar un perfil el cliente confirma que
las casillas que este deja vacías o a cero no le son aplicables. Se rechazan campos desconocidos.

- **303.** `draft("iva303", data)` aporta la liquidación trimestral. Régimen general a un tipo,
  compras corrientes, sin saldos anteriores, SII, prorrata especial ni exoneración del 390.
  Admite también `intra_eu` como lista de bases, `imports`, `exports`, `own_use`,
  `surcharge_subset` y `surcharge_bps`. Los resultados negativos se dejan a compensar.
- **130.** `draft("autonomos", data)` aporta obligación y pago. Estimación directa sin pagos
  previos deducibles, vivienda ni actividades agrícolas. Indicar importes acumulados desde enero
  en `gross_business_income_cents`, `deductible_business_expenses_cents`,
  `quarter_net_income_cents` y `withheld_cents`, más `prior_year_net_income_cents`.
  El neto debe cuadrar con ingresos menos gastos. Una segunda ejecución sin retenciones y
  fuera del tramo de minoración aísla la casilla 04. Ambas constan en la traza. Se rechaza el
  caso en que el ingreso truncado a cero impide desglosar la minoración.
- **111 y 115.** El cliente aporta los agregados reales de perceptores, bases y retenciones.
  En el 115, `data` tiene la forma `{"recipients":2,"base_cents":123456,"withheld_cents":23457}`.
  En el 111 se indica un objeto igual por grupo en `employment`, `professionals`,
  `employment_in_kind` o `professionals_in_kind`. La traza Catala queda vacía.
- **202.** Ejercicio natural y tipo único informado en `applicable_tax_rate` como
  `"0.25"`, `"0.23"` para ERD o `"0.15"`. Se requieren el código `cnae` de cuatro cifras,
  `entity_under_article_29_4_or_5`, `period_instalment_option_exercised` y
  `net_turnover_previous_twelve_months_cents`. Se presupone que los doce meses anteriores
  coinciden con el ejercicio previo. Quedan fuera la DA 14.ª, las escalas y resultados negativos.
  `Lis_instalment_payment` determina la modalidad y el pago.
  - Para el art. 40.2 se aportan `prior_period_gross_tax_cents`,
    `prior_period_deductions_and_bonuses_cents` y `prior_period_withholdings_and_payments_on_account_cents`.
  - Para el art. 40.3 se requieren `partial_period_taxable_base_cents` igual al resultado
    contable sin correcciones, `period_bonuses_cents`, `withholdings_and_payments_on_account_cents`
    y `prior_instalments_of_the_period_cents`. Las ejecuciones auxiliares sin minoraciones
    obtienen el bruto y el porcentaje sobre una base de 100 euros.

## API y comprobaciones

El integrador monta `engine.api.routes_verifactu_boe.router` con `app.include_router(router)`
en un servicio con control de acceso. El router no mantiene estado ni se registra por sí solo.

- `POST /v1/verifactu/alta` recibe los argumentos de `alta` junto con los objetos `system` e
  `invoice` del ejemplo, `environment` opcional y el `record` anterior en `previous`. Devuelve
  `record`, `huella`, `xml`, `qr_url` y `submitted`.
- `POST /v1/verifactu/verificar-cadena` recibe `records` y opcionalmente `expected_head`.
  Devuelve `valid`.
- `POST /v1/boe/exportar/{modelo}` recibe los argumentos de `export_boe` salvo el modelo y la ruta.
  Para guardar, el administrador configura `QUOD_BOE_DIR` con un directorio privado existente.
  El cliente aporta `filename` terminado en `.txt` o `.boe`, sin directorios, y `confirmed=true`.

Las pruebas reproducen las dos altas y la anulación del [documento de huella de la AEAT](https://www.agenciatributaria.es/static_files/AEAT_Desarrolladores/EEDD/IVA/VERI-FACTU/Veri-Factu_especificaciones_huella_hash_registros.pdf).
También comprueban manipulación, XML, URL, posiciones de registro, importes, permisos y rutas HTTP.

```bash
nix develop --command pytest tests/engine/test_verifactu_boe.py -q
python3 scripts/check_repo.py
```

Referencias adicionales en el [RD 1007/2023](https://www.boe.es/buscar/act.php?id=BOE-A-2023-24840),
la [Orden HAC/1177/2024](https://www.boe.es/eli/es/o/2024/10/17/hac1177/con),
el [XSD de SuministroInformacion](https://prewww2.aeat.es/static_files/common/internet/dep/aplicaciones/es/aeat/tikeV1.0/cont/ws/SuministroInformacion.xsd),
la [especificación del QR](https://www.agenciatributaria.es/static_files/AEAT_Desarrolladores/EEDD/IVA/VERI-FACTU/DetalleEspecificacTecnCodigoQRfactura.pdf)
y las [instrucciones del 130](https://sede.agenciatributaria.gob.es/Sede/impuestos-tasas/impuesto-sobre-renta-personas-fisicas/modelo-130-irpf______esionales-estimacion-directa-fraccionado_/instrucciones.html).
