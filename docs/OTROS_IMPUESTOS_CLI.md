# Borradores locales de otros impuestos · 2026

La CLI calcula en local con el backend Python generado por Catala. Produce un **borrador
parcial** para revisar importes. No identifica al contribuyente, inicia sesión, firma ni
presenta declaraciones. No hay un diseño de registro interno para estos modelos. El fichero
es JSON de Quod y carece de validez como fichero de presentación.

## Uso

Desde la raíz del repositorio, prepara los paquetes una vez y vuelve a compilarlos cuando
cambie Catala o una fuente.

```bash
nix develop
scripts/clerk_slot.sh clerk build lirpf_2026 iva_2026 ip_2026 lgss_2026 isd_2026 ccaa_2026

python3 -m engine.cli_impuestos iva303 --input iva.json
python3 -m engine.cli_impuestos patrimonio714 --input patrimonio.json --format json
python3 -m engine.cli_impuestos autonomos --input actividad.json --format compact
python3 -m engine.cli_impuestos isd --input donacion.json --out borrador.json --confirmar
```

- `compact` es el formato predeterminado. Resume en una línea las cifras principales en
  céntimos. En los indicadores, 1 significa sí y 0 significa no. Un guion indica dato ausente.
- `json` escribe en stdout el informe completo con claves ordenadas y sin espacios superfluos.
  Con la misma entrada, fuentes, matriz y compilación, los bytes son reproducibles.
- `--out` siempre guarda ese JSON completo, incluso con stdout compacto. Exige `--confirmar`
  en cada ejecución. El destino debe ser nuevo y su directorio debe existir. Se publica con
  permisos `0600` mediante un enlace duro en el mismo directorio, sin reemplazar archivos ni
  seguir enlaces en el destino. Evita redirigir stdout si necesitas esas garantías.
- Se rechazan las claves duplicadas, desconocidas o de tipo incorrecto. Un error produce un
  código de salida distinto de cero. No hay alternativa de cálculo sin el backend compilado.

Las entradas son objetos JSON UTF-8. Los importes son **enteros en céntimos** y las fracciones
son cadenas como `"0.70"`. Los ejemplos son sintéticos. No incluyas NIF ni otros identificadores.

## IVA · 303

```json
{"quarter":1,"rate_bps":2100,"sales":[100000,20000],"domestic_purchases":[20000]}
```

La salida de este ejemplo es `303/2026 borrador parcial cént. 1T 27=25200 45=4200 71=21000`.
Se requieren `quarter` (1 a 4) y `rate_bps` (0, 400, 1000 o 2100 puntos básicos).
Se admite un único tipo por liquidación general trimestral en territorio común.
El valor opcional de `scope` es `vat_quarter`.

| Datos opcionales de la vertical | Formato |
| --- | --- |
| `sales`, `domestic_purchases`, `intra_eu`, `sales_adjustments`, `purchase_adjustments` | Listas de bases, con signo en los ajustes |
| `own_use`, `imports`, `prior_invoice_received`, `undercharged_purchase`, `surcharge_subset`, `exports` | Bases en céntimos |
| `invoiced_rate_bps`, `surcharge_bps` | Tipo facturado de la compra y recargo general de 520 puntos básicos |
| `carry`, `apply_credit` | Saldo previo y booleano que solicita aplicarlo |

Las bases omitidas no aportan importe. La vertical distingue devengado [27], deducible [45],
resultado previo [46] y resultado [71]. Los tipos en [02], [05], [08], [23], [65] y [151]
se expresan en porcentaje. El recargo solo se admite con el tipo general. Si el saldo a
compensar incluye crédito anterior no se traslada en bloque a [72]. El mapa incluye casillas
sin productor para el simplificado, operaciones especiales, rectificaciones y datos anuales.
Quedan fuera el cálculo por módulos, la devolución a petición y el reparto foral.
Véanse el [modelo 303 publicado en 2026](https://www.boe.es/boe/dias/2026/01/26/pdfs/BOE-A-2026-1761.pdf#page=12)
y las [instrucciones de la AEAT](https://sede.agenciatributaria.gob.es/Sede/todas-gestiones/impuestos-tasas/iva/modelo-303-iva-autoliquidacion_/instrucciones-2026/instrucciones-02-12-2t-4t-2026.html).

## Patrimonio · 714

```json
{"assets_cents":100000000,"irpf_gross_tax_cents":1000000,"irpf_general_base_cents":5000000}
```

Se requiere `assets_cents`. Es la cartera consolidada, sin los bienes que se añadan
por separado. La cadena admite los campos de [WealthCase](../engine/vertical_patrimonio_isd.py)
salvo `regional_ip_scale` y `regional_ip_scale_approved`. Usa la escala estatal y admite
un mínimo exento y una bonificación aportados por el usuario. No selecciona automáticamente
la normativa autonómica. El mínimo predeterminado es 70000000 céntimos. Revisa los datos
del límite conjunto, en especial las bases general y del ahorro y la cuota íntegra del IRPF.
Los importes de IRPF omitidos se toman como cero y pueden cambiar la cuota.

La referencia de numeración es el [D-714 de 2025, páginas 9 y 10](https://www.boe.es/boe/dias/2026/03/27/pdfs/BOE-A-2026-7041.pdf#page=84).
El JSON distingue `form_year=2025` de `year=2026`. La numeración es provisional para 2026.
Se muestran, entre otras, base imponible [25], liquidable [27], cuota íntegra [29],
cuota tras el límite [40] e ingreso [55]. La obligación de declarar y el ITSGF están en
`values`. El ITSGF no se mezcla con las casillas del 714.

## Actividad económica y pago fraccionado · 130

```json
{"gross_business_income_cents":3600000,"deductible_business_expenses_cents":600000,"quarter_net_income_cents":1000000,"prior_year_net_income_cents":2000000,"withheld_cents":10000}
```

Se requieren los ingresos íntegros anuales, el neto acumulado hasta el fin del trimestre
(`quarter_net_income_cents`) y el neto del año anterior (`prior_year_net_income_cents`).
La estimación es `simplified` por defecto o `normal`. La actividad se considera profesional
salvo `professional_activity=false`. El porcentaje de ingresos sujetos a retención del año
anterior se indica en `withheld_percentage` y las retenciones acumuladas en `withheld_cents`.
Ambos valen cero por defecto.

La vertical calcula por separado el rendimiento anual y el pago fraccionado. Los importes
anuales no se trasladan a las casillas acumuladas [01] y [02]. Se publican el neto [03] y
las retenciones [06]. Se asumen cero pagos anteriores, sin inicio de actividad, vivienda,
actividades agrícolas, complementarias ni otros ajustes. El ingreso positivo se refleja
en [17] y [19]. Cuando Catala da un ingreso de cero, el signo de [19] queda indeterminado.
Consulta `mod130_obliged` y `mod130_payment` en `values` y las
[instrucciones del modelo 130](https://sede.agenciatributaria.gob.es/Sede/impuestos-tasas/impuesto-sobre-renta-personas-fisicas/modelo-130-irpf______esionales-estimacion-directa-fraccionado_/instrucciones.html).

Se admiten los campos de [AutonomousCase](../engine/vertical_autonomos.py) salvo las tablas,
los tipos de cotización y el índice manual de tramo. Las fechas son listas `[año,mes,día]`.
La cadena auxiliar RETA e IVA parte de cero cotizaciones aportadas y ventas sujetas si se omiten.
El desglose independiente de gastos simplificados requiere `net_income_before_provisions_cents`.

## ISD · donación de dinero, 651

```json
{"region":"madrid","amount_cents":20000000,"relationship_group":"GroupII","formalized_in_public_deed":true,"source_of_funds_documented":true}
```

Donación única en pleno dominio a una persona física, aceptada, sin cargas, deudas,
acumulaciones, ingreso fuera de plazo, deducción internacional ni reducciones especiales
salvo la indicada para Madrid. No cubre herencias. Son obligatorios `region`, `amount_cents`,
`relationship_group` (`GroupI` a `GroupIV`) y `formalized_in_public_deed`. El patrimonio
previo `preexisting_wealth_cents` se presupone cero. El usuario aporta la región y el grupo
aplicables. No se resuelven puntos de conexión ni equiparaciones. Los coeficientes del 651
son cadenas exactas, por ejemplo `"1"` o una fracción racional.

| Región y referencia de casillas | Hechos y límite del cálculo |
| --- | --- |
| [madrid](https://www.comunidad.madrid/docs/assets/2023/03/17/ov-orden_23_febrero_pdf.pdf#page=35) | Exige `source_of_funds_documented` para el origen justificado y manifestado. Se presupone escritura exigible y en plazo y declaración íntegra. La reducción en metálico [05] usa `eligible_purpose` (destino admisible dentro de un año), `destination_in_deed` y `second_degree_collateral` (consanguinidad), falsos por defecto. Sin reducciones previas. Tarifa [10], bonificación [20] e ingreso [26]. |
| [andalucia](https://www.juntadeandalucia.es/export/drupaljda/Decreto_ley%201_2019%2C%20modifica%20Texto%20Refundido%20disposiciones%20en%20materia%20de%20tributos%20cedidos.pdf#page=29) | Oleada 8. Exige `delivery_date` como `"2026-03-04"` y `source_of_funds_documented`. Entrega única simultánea con el documento, declaración espontánea completa, sin reducciones. Escala [109], coeficiente [110], bonificación [271] y cuota líquida [272]. |
| [galicia](https://www.atriga.gal/documents/20632401/21069652/MK651-instrucciones-es-%2B01012026.pdf/547c5b49-43e2-4bd3-8bb4-7283e4694c9b) | Donación ordinaria sin reducciones. La cadena termina en cuota tributaria [32]. Quedan pendientes el exceso [33], la cuota ajustada [34] y el ingreso [38]. |
| [state](https://sede.agenciatributaria.gob.es/static_files/Sede/Procedimiento_ayuda/G703/Instrucciones_651_No_res_V06.pdf) | Comparación con la tarifa estatal sin reducciones. Se usa la numeración estatal hasta [44]. No determina si procede presentar ante la AEAT. |

Cualquier otra región se rechaza. Los mapas se refieren a los formularios enlazados y
no acreditan la vigencia de un diseño electrónico de presentación para 2026.

## Evidencia y límites comunes

`boxes` contiene las casillas de liquidación numeradas. `null` significa fuera de alcance,
sin datos o sin productor. No equivale a cero. No se exportan los anexos identificativos.
`values` conserva también salidas auxiliares. `status` siempre es `borrador_parcial`.

`trace` agrupa los scopes que devolvieron resultado, incluidos los anidados, con nombre
de módulo y scope, número de llamadas, ruta de fuente, SHA-256 del archivo Catala y
`coverage_state` leído de [COVERAGE.md](COVERAGE.md). El registro observa las estructuras de
entrada y salida del backend Python de Catala 1.3.2 en el hilo de cálculo. La huella
corresponde al fuente local y por sí sola no certifica que el compilado esté actualizado.
Sin fuente, estado o traza se bloquea el borrador.

`auditado` indica la auditoría registrada. `validado_aeat` exige además el contraste oficial
al céntimo y las puertas de verificación del proyecto. Ambos estados corresponden a módulos.
Ni la CLI, ni el mapa de casillas, ni la declaración completa heredan esa validación.

```bash
nix develop --command pytest tests/engine/test_modelos_otros_export.py -q
python3 scripts/check_repo.py
```
