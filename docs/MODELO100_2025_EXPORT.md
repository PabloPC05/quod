# Modelo 100 · Exportación de Renta 2025

Quod genera **declaraciones iniciales sintéticas** de Madrid y Galicia, las calcula con Catala
y comprueba el XML contra el esquema de la AEAT sin conexión. El diseño también permite
representar una rectificativa. La aceptación de ese XML por la sede queda pendiente de prueba
manual. El exportador no admite datos personales externos ni realiza trámites.

## Especificación fijada el 29 de diciembre de 2026

La [Orden HAC/277/2026, art. 3 y anexo I](https://www.boe.es/eli/es/o/2026/03/25/hac277)
aprueba el modelo del ejercicio. En [Diseños de registro, modelos 100 a 199](https://sede.agenciatributaria.gob.es/Sede/ayuda/disenos-registro/modelos-100-199.html)
la AEAT publica para el 100 el XSD y los dos diccionarios siguientes. No figura un diseño
posicional adicional para el 100 de 2025. Se conservan los bytes originales en
[`engine/schema/modelo100/2025/`](../engine/schema/modelo100/2025/).

| Enlace oficial | Actualización AEAT | SHA-256 |
| --- | --- | --- |
| [Renta2025.xsd](https://sede.agenciatributaria.gob.es/static_files/Sede/Disenyo_registro/DR_100_199/Renta2025.xsd) | 09/12/2026 | `7b3b7921ba4f7c3c7ec5f3809a08f1d06eb8ed02cbd13e22326e2e410785a780` |
| [Diccionario de declaración individual](https://sede.agenciatributaria.gob.es/static_files/Sede/Disenyo_registro/DR_100_199/diccionarioXSD_2025.properties) | 10/10/2026 | `227eb76546184338bbef260781e115c746fd971719173b3cda85035f9cd1264f` |
| [Diccionario de toma de datos](https://sede.agenciatributaria.gob.es/static_files/Sede/Disenyo_registro/DR_100_199/diccionarioDlgXSD_2025.properties) | 10/12/2026 | `e0ef397a576ce90b47d05491db19b3f02c64ff2477dfeb8d759ad93a828a408a` |

El XSD define el orden y las cardinalidades. La raíz `Declaracion` lleva `modelo="100"`,
`ejercicio="2025"`, `periodo="0A"` y `versionxsd="1.02"` (también admite 1.00 y 1.01).
En `Aux`, Quod elige `Idioma=E` y la marca local `VERSION=QUOD` de cuatro caracteres.
La documentación consultada no asigna a Quod una versión de programa homologada.
El validador usa `xmlschema` de Nix en modo estricto. `lxml` rechazó el escape `\·` de la
línea 292 del original. No se corrige ni se transforma el esquema.

## Importación y rectificaciones

La [ayuda de presentación mediante fichero externo](https://sede.agenciatributaria.gob.es/Sede/ayuda/consultas-informaticas/renta-ayuda-tecnica/presentar-declaracion-mediante-fichero-generado-externo.html)
sitúa **Importar XML** tras la identificación en el trámite de presentación mediante fichero.
Se puede revisar el resumen, obtener una vista previa y validar. Por esta vía no se consultan
datos fiscales. Los avisos permiten continuar, las advertencias exigen confirmar su lectura
y los errores deben corregirse. La [carga de Renta WEB Open](https://sede.agenciatributaria.gob.es/Sede/ayuda/consultas-informaticas/renta-ayuda-tecnica/renta-web-open.html)
recupera sesiones `.ses` creadas por el simulador. Esa función no acredita la importación de XML.

**Rectificativa de la misma modalidad.** Según el [Manual práctico 2025, cap. 18](https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c18-cuota-liquida-resultante-autoliquidacion/regularizacion-situaciones-tributarias/general.html)
se incorpora la declaración completa corregida del mismo concepto, ejercicio y período.
El XSD sitúa `OtraDeclaracion` antes de `DatosEconomicos`. Las rutas de esta tabla son relativas
a `OtraDeclaracion`, con `AR` como abreviatura de `AutoliquidacionRectificativa`.

| Dato | Ruta o regla en el diseño |
| --- | --- |
| Marca 103 | `AR/OTRADECLARACION` obligatorio. La marca activa es `1` en XML (`tipo_logico` admite 0 o 1). |
| Justificante 104 | `PJUSTIFICANTEOD` obligatorio tras el bloque `AR`. Dentro de `AR/DatosDeclaracionPrevia` también es obligatorio `JUSTFDLG`. Ambos admiten de 1 a 13 dígitos. El XSD no coteja sus valores. |
| Antecedentes | Tras `JUSTFDLG` se admiten `INGPREVIOS`, `PAGOSPRE`, `PAGOSDEB` y `DEVACORDADAS`, en ese orden. Son opcionales, de 0 a 99.999.999,99 € con hasta dos decimales. |
| Motivo | `AR/ZAUTORE` (107) para el supuesto general, `AR/Complementaria/Z10` a `Z23` (108 a 121) para los específicos. El cambio de modalidad sigue la rama alternativa `CambioModalidad`. |
| Discrepancia de criterio | En `DatosEconomicos/Resultados/CalculoImpuestoRes/DatosExtra`, `EXTRA` (122) y `AJUEXTRA` (0669). El manual reserva el ajuste a los casos en que no quepa en las otras casillas. |
| Regularización | `DatosEconomicos/Resultados/RegularizacionRes` recoge `REINGRE` (0676), `REDEACO` (0677) y `REAUTORE` (0685). |

El diccionario de toma de datos describe `INGPREVIOS` como resultado previo a ingresar,
`PAGOSPRE` como ingreso efectivo y `PAGOSDEB` como deuda pendiente. **Hay una discrepancia**
en `DEVACORDADAS`. Su descripción habla de ingreso de 2024, mientras que el diccionario
de resultados identifica `REDEACO` como devolución acordada de 2025. Quod no deduce de ello
una equivalencia automática.

La [guía de modificación de una declaración presentada](https://sede.agenciatributaria.gob.es/Sede/ayuda/consultas-informaticas/renta-ayuda-tecnica/modificar-declaracion-presentada.html)
documenta cómo Renta WEB recupera el justificante y los importes del expediente. La guía
de fichero externo no garantiza esa recuperación ni detalla la admisión o exclusión de
rectificativas. El test local comprueba únicamente la estructura y la obligatoriedad de ambos
justificantes. No se ha accedido al expediente de nadie ni se ha presentado declaración alguna.

## Caso reproducible y uso desde MCP

Con el backend Python generado por `clerk build`, la herramienta puede llamar a
[`generar_xml(case_id, confirmed=...)`](../engine/modelo100_export.py). Debe transmitir la
confirmación expresa de la persona en cada llamada. Solo se acepta el booleano `True`.
La función devuelve texto XML UTF-8 ya validado. `validar_xml(xml)` acepta texto o bytes
en memoria y lanza `ValueError` si falla la validación.

| Caso | Código CA | 0505 | 0545 | 0546 | 0670 |
| --- | --- | ---: | ---: | ---: | ---: |
| [`rwo_2025_madrid_30000`](../tests/golden_aeat/rwo_2025_cache/madrid_30000.response.json) | 12 | 26.050,00 | 2.463,00 | 2.135,02 | 4.598,02 |
| [`rwo_2025_galicia_30000`](../tests/golden_aeat/rwo_2025_cache/galicia_30000.response.json) | 11 | 26.050,00 | 2.463,00 | 2.331,60 | 4.794,60 |

Ambos casos usan el titular ficticio de la captura, soltero, nacido el 01/01/1990,
tributación individual (`TIPOTRIBUTACION=1`, `titular=2`), 30.000 € de trabajo y 1.950 €
de cotizaciones, sin retenciones, ahorro ni deducciones. `IDII` y `GSS` llevan el detalle,
`TPDIN` y `TPGSS` los totales. No se incluyen forma de pago, cuenta bancaria ni firma.

Se exportan los importes por su significado. En `evaluate_irpf_2025` la clave interna
`0585` contiene el total (`CLIQT`, 0587) y `0595` la diferencial (`CDIF`, 0610).
En estos dos casos las cuotas 0570 y 0571 coinciden con 0585 y 0586 respectivamente,
y 0587 coincide con 0595 (`CAUTLIQ`). Estas igualdades no se generalizan a otros perfiles.

```bash
nix develop
scripts/clerk_slot.sh clerk build
python3 -m pytest tests/engine/test_modelo100_export.py -q
python3 scripts/check_repo.py
```

Para inspeccionar el XML sintético localmente tras confirmar su generación, dentro del mismo entorno:

```bash
PYTHONPATH=engine python3 -c 'from modelo100_export import generar_xml; print(generar_xml("rwo_2025_madrid_30000", confirmed=True))'
```

La validación local comprueba el diseño y las pruebas contrastan importes con capturas previas.
Quedan fuera la identificación, las comprobaciones censales y de negocio de la sede, la
importación real y la presentación. Los ejemplos sintéticos no deben presentarse.
