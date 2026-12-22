# Auditoría ciega R20 de 2026

Comparé las altas de `src/full20/2026` entre `b59d3332` y `0add4a17` con los intervalos y SHA-256 de `articles.json` y `deps.json` y las convenciones de `public.json`. No consulté pruebas ni historial. Es una revisión estática del corpus fijado.

**1 artículo íntegro, 16 parciales y 3 suspendidos.** Se exige resolver el artículo desde hechos, con las remisiones necesarias trazables. La calificación integral de R20-16 solo alcanza la atribución de competencia que regula el artículo. No implica validación oficial ni prueba de motores. Las restricciones del contrato pueden permitir aciertos en todo el dominio ensayado aunque falten supuestos legales.

| ID | Fuente y líneas | Dictamen | Sangría de notas modificada | Fundamento |
|---|---|---|---|---|
| R20-01 | CCAA_ARAGON 1747–1764 | parcial | sí | Tramos y tipo marginal completos para una base dada. base_amount exige la base imponible ya determinada sin trazabilidad a hechos o módulo de origen. |
| R20-02 | ORDEN_HFP_793_2023_VEHICULO 63–66 | parcial | no | Ambas tarifas y distancia cubiertas. El contrato de tarifas deja fuera la remisión al art. 18.1 RD 462/2002, ausente de las dependencias. |
| R20-03 | RDL_1_2002_PLANES_PENSIONES 912–917 | parcial | no | El 5 % se compara sin redondeo y las dos exclusiones se distinguen. Una operación por categoría impide combinar varios débitos con estados de liquidación distintos sin calcular subtotales fuera. |
| R20-04 | ISD_29_1987 276–283 | parcial | sí | La presunción y pruebas se aplican al caudal agregado. Faltan naturaleza y uso por bien para revisar el perímetro del ajuar y resolver los supuestos que el módulo remite a revisión. |
| R20-05 | RIVA_1624_1992 2178–2187 | parcial | sí | El anexo y la tolerancia se trasladan, pero una lámina de 12,5 kg produce rechazo sin la revisión exigida por el contrato. Falta resolver su encaje en el art. 51 bis. |
| R20-06 | LGSS_8_2015 3133–3144 | parcial | sí | La cuantía y extinción parten de prestación reconocida y daily_base externa. Faltan base de IT trazable y acceso de los arts. 183 y 184, incluida la reducción compartida de media hora. |
| R20-07 | CCAA_CATALUNA 689–694 | parcial | no | Cinco años y fallecimiento modelados. Se presupone la reducción por participaciones de los arts. 631-10 a 13. Falta vincular la entidad y los requisitos de participación y dirección. |
| R20-08 | CCAA_CATALUNA 847–852 | parcial | no | Diez años y fallecimiento modelados. Falta identificar la finca que habilita la reducción del art. 631-27 y trazar el bien subrogado. |
| R20-09 | CCAA_CATALUNA 749–758 | parcial | sí | Diez años y fallecimiento modelados. El contrato no identifica los requisitos forestales del art. 631-20 ni traza la subrogación. |
| R20-10 | CCAA_CATALUNA 837–842 | parcial | no | Cinco años, fallecimiento y adquisición pública gratuita modelados. Falta identificar los bienes del art. 631-25 y trazar la subrogación. |
| R20-11 | CCAA_CATALUNA 1109–1114 | parcial | no | Diez años desde negocio gratuito y fallecimiento modelados. Se presupone el supuesto forestal del art. 632-16 y queda sin resolver la concurrencia de incumplimiento y excepción. |
| R20-12 | CCAA_CATALUNA 1089–1094 | parcial | no | Cinco años, fallecimiento y adquisición pública gratuita modelados. Se presupone la calificación del art. 632-14 y queda sin resolver la concurrencia de incumplimiento y excepción. |
| R20-13 | CCAA_GALICIA 1327–1338 | suspendido | sí | DT tercera mientras se aplique ITSGF. La suspensión se fija por constante. El régimen sustitutivo recibe cuotas externas y omite la escala transitoria. |
| R20-14 | CCAA_ILLES_BALEARS 888–897 | parcial | sí | El mínimo se activa solo por residencia. Falta determinar obligación personal según art. 5 de la Ley del Impuesto sobre el Patrimonio y trazar la base. |
| R20-15 | CCAA_EXTREMADURA 1778–1781 | parcial | no | Se cubre la exención autonómica hasta 3.000 euros. La remisión estatal queda en revisión sin reglas ni enlace. |
| R20-16 | LEY_16_1985_PATRIMONIO_HISTORICO 749–756 | íntegro | sí | La cuantía de la multa determina los dos grupos de autoridad. La igualdad en 150.253,03 euros corresponde al organismo ejecutor. El artículo no reparte competencias entre consejos. |
| R20-17 | LGSS_8_2015 2475–2480 | parcial | no | Solo pactos monetarios. La comparación con recorded_base no deriva la base del art. 147 ni detecta una cláusula de alteración sin cifra. |
| R20-18 | CCAA_LA_RIOJA 147–150 | suspendido | no | DA primera desde 2023. Se convierte el peso a toneladas pero la base efectiva queda anulada. Faltan definiciones remitidas del art. 4 y exenciones del art. 6 para reconstruir el régimen. |
| R20-19 | CCAA_LA_RIOJA 177–182 | suspendido | no | DA primera desde 2023. No hay devengo observable en 2026. Las fechas son marcadores ignorados y faltan las remisiones del art. 4 y exenciones del art. 6. |
| R20-20 | LIS_27_2014 1536–1543 | parcial | no | Devengo al cierre con supuestos del art. 27. still_subject presupone la sujeción resultante y solo cabe un cambio por categoría. El contrato mezcla disolución y fecha de extinción en el supuesto 27.2.a. |

## Controles y límites

Las huellas coinciden. En ocho módulos el bloque solo coincide tras quitar cuatro espacios delante de las citas editoriales. El texto normativo se conserva, pero esos bloques no son copias byte a byte. Para repetir el cotejo, leer cada intervalo inclusivo desde la línea 1, retirar blancos exteriores y buscarlo primero literalmente y después sustituyendo `    >` por `>` en el módulo. La ruta corresponde al nombre de módulo en minúsculas.

No observé negaciones para ocultar conflictos ni productos monetarios encadenados. En R20-07 a 12 la revisión de sucesos concurrentes suspende la decisión. Los arts. 631-33 y 632-19 también prevén regularización e intereses fuera del contrato. En R20-13 se redondea la bonificación ordinaria antes de restar importes enteros en céntimos, con suelo cero. Conviene mantener decimal hasta la salida para cumplir la regla de redondeo único.

Los informes dejan vacías las fronteras y clases de prueba porque esta revisión es ciega. Las dudas altas bloquean el cierre integral, incluidas las suspensiones para las que se necesita separar el régimen nominal de la aplicación efectiva.
