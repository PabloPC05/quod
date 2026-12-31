# Renta WEB Open 2025 y Quod

Ocho simulaciones anónimas de PARE-RW25 con el cliente HTTP de Quod. El declarante de prueba
es soltero, nació el 01/01/1990 y declara individualmente 30.000 € de trabajo y 1.950 € de
Seguridad Social. Sin retenciones ni pagos a cuenta. No se presentó ninguna declaración.

## Contraste al céntimo

Importes en euros salvo la última columna. Las columnas intermedias coinciden en RWO y
Catala (Python y C). La diferencia es Quod menos RWO en la cuota diferencial, casilla 0610.

| Perfil | 0435 | 0460 | 0505 | 0519 | 0520 | 0545 | 0546 | 0570 | 0571 | RWO 0610 | Quod 0610 | Δ cént. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Madrid, plan 1.500 € | 26.050 | 0 | 24.550 | 5.550 | 5.956,65 | 2.238 | 1.943,02 | 2.238 | 1.943,02 | 4.181,02 | 4.181,02 | 0 |
| Madrid, plan 1.499,97 € | 26.050 | 0 | 24.550,03 | 5.550 | 5.956,65 | 2.238 | 1.943,02 | 2.238 | 1.943,02 | 4.181,02 | 4.181,02 | 0 |
| Galicia, plan 1.500 € | 26.050 | 0 | 24.550 | 5.550 | 5.789 | 2.238 | 2.108,10 | 2.238 | 2.108,10 | 4.346,10 | 4.346,10 | 0 |
| Galicia, plan 1.499,97 € | 26.050 | 0 | 24.550,03 | 5.550 | 5.789 | 2.238 | 2.108,10 | 2.238 | 2.108,10 | 4.346,10 | 4.346,10 | 0 |
| Madrid, hijo | 26.050 | 0 | 26.050 | 7.950 | 8.532,50 | 2.235 | 1.916,08 | 2.235 | 1.916,08 | 4.151,08 | 4.151,08 | 0 |
| Madrid, alquiler | 32.050 | 0 | 32.050 | 5.550 | 5.956,65 | 3.363 | 2.903,02 | 3.363 | 2.903,02 | 6.266,02 | 6.266,02 | 0 |
| Madrid, acciones | 26.050 | 2.500 | 26.050 | 5.550 | 5.956,65 | 2.700,50 | 2.372,52 | 2.700,50 | 2.372,52 | 5.073,02 | 5.073,02 | 0 |
| Madrid, donativo | 26.050 | 0 | 26.050 | 5.550 | 5.956,65 | 2.463 | 2.135,02 | 2.453 | 2.125,02 | 4.578,02 | 4.578,02 | 0 |

Las capturas de referencia sin aportación de `../rwo_2025_cache/` dan 4.598,02 € en Madrid y
4.794,60 € en Galicia. El optimizador propone 1.499,97 €. El ahorro de 2025 coincide con RWO
en ambos territorios (417,00 € y 448,50 € respectivamente). Estos perfiles no prueban el límite
porcentual, los incrementos de empleo ni las aportaciones de autónomos. Los dos casos de
1.500 € figuran también como goldens ejecutables en el registro general.

## Procedencia y reproducción

`MANIFEST.json` fija con SHA-256 el JSON de entrada del CLI, la respuesta procesada y la traza
HTTP completa comprimida con gzip. Las sesiones fueron secuenciales, siempre con
`--min-delay-ms 2500`. La prueba `tests/engine/test_rwo_2025_extended_goldens.py` trabaja sin red.
Vincula cada identificador de widget a los eventos de la misma sesión y toma los esperados
del resumen de la AEAT. Los identificadores efímeros no se reutilizan entre sesiones.

Los cuatro planes se capturaron con `tests/golden_aeat/capture/renta-open-cli/cli.ts simulate`, usando
`--input`, `--trace-file`, `--min-delay-ms 2500` y `--json`. El diálogo de la 0465 recibió
la aportación en `V01PP2ORGEA`. El resumen confirma la reducción aplicada.

En los otros cuatro perfiles se enviaron eventos adicionales con `ZkSession.sendEvents` del
mismo cliente. El JSON de entrada y `input_applied` solo contienen los datos del CLI.
Para reproducir el caso completo hay que introducir además los datos de la traza antes de
abrir el resumen. Ninguno de estos diálogos quedó pendiente.

- **Hijo.** Antes de aceptar los datos iniciales se abrió `winDlgDFDescendientesMenores` desde
  la primera fila de menores. Se indicó MENOR PRUEBA, fecha 01/01/2018 en `FNACHMENDLG`
  con `rawValue`, vinculación B y comunidad MADRID. Sin rentas, discapacidad ni prorrateo.
- **Alquiler.** Desde la 0102 se abrió `botonPC`. Inmueble urbano de prueba, propiedad del
  100 %, situación 4, dirección LOCAL DE PRUEBA QUOD, uso arrendamiento. En información
  adicional se eligió `TAR2` (otros arrendamientos), 365 días tanto en `DIASARR` como en
  `DIASARRAM` y 6.000 € en `V02II`. Se confirmó que no había amortización ni retenciones.
  Sin reducción por vivienda ni gastos.
- **Acciones.** Desde la 0328 se abrió `botonG2B_A`. Emisora QUOD PRUEBA, transmisión
  a cotización de 12.500 € en `IT` y adquisición de 10.000 € en `IA`. Sin exenciones.
- **Donativo.** En la página de la 0723 se abrió `botonFAUP`. Se introdujeron 200 € en
  `IMPFAUP` para una fundación fuera de la Ley 49/2002. La deducción de la 0724 se reparte
  en 10 € estatales y 10 € autonómicos.

La igualdad de 0595 y 0610 en estos perfiles se debe a las retenciones nulas. Una captura
anterior de intereses con retención de 152 € comprueba por separado la 0595 (4.750,02 €)
y la 0610 (4.598,02 €).

Para verificar sin red que las trazas producen exactamente los resúmenes guardados, ejecutar
`node --test tests/golden_aeat/rwo_2025_extended_cache/replay.test.ts` desde la raíz.
La reproducción sustituye el transporte HTTP por la lectura local de cada respuesta.
