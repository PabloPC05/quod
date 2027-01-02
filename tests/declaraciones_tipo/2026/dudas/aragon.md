# Dudas y lecturas — Aragón (Renta 2026)

Documento propio de la comunidad; no modifica `DUDAS.md` ni `README.md`.
Los importes se expresan en céntimos cuando se indica `c` y en euros cuando se
indica `€` (100 c = 1 €). La fuente fijada es
`sources/ccaa/2026/aragon/BOA-d-2005-90006.md`, SHA-256
`9b58257aa8c16997d73fd3d9b6c0e0c52389879af2233727945a702e3e80e5a0`.

## 1. Vigencia y cobertura de la fuente

La cabecera del fichero fijado declara `last_updated: "2025-07-08"`,
`source_updated_at: "2025-07-17T10:40:01Z"`, `status: "in_force"` y
`consolidation_status: "Finalizado"`. El art. 110-1 contiene la escala con
efectos desde 2023 (Ley 17/2023); los arts. 110-21 y 110-22 fueron añadidos por
esa misma ley. En las referencias del fichero no se ha identificado una
modificación del capítulo de IRPF con efectos en 2026 posterior a esa
consolidación.

**Lectura adoptada:** se aplica el texto fijado tal cual al devengo 31-12-2026;
no se anticipan reformas de 2027 ni se completan silenciosamente posibles
cambios de 2026. **Limitación:** la instantánea es anterior al ejercicio y no
permite acreditar que no exista una norma posterior no incorporada. Efecto
identificado sobre los cálculos: **0 c**; efecto de una reforma no localizada:
no cuanticable sin su texto. Esta limitación debe revisarse al disponer de una
consolidación 2026 posterior.

## 2. Mínimo personal y familiar autonómico

**Texto literal (art. 56.3 LIRPF):** «El mínimo personal y familiar será el
resultado de sumar el mínimo del contribuyente y los mínimos por descendientes,
ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de
esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen
autonómico en los importes que [...] hayan sido aprobados por la Comunidad
Autónoma».

El capítulo de IRPF del TR de Aragón fija la escala y las deducciones, pero no
contiene unas cuantías propias de mínimo que sustituyan a las estatales.

- **Lectura primaria adoptada:** aplicar los arts. 57-61 LIRPF sin incremento ni
  minoración autonómica. Así, los mínimos son 555.000 c en P1/P2/P6/P7/P8;
  810.000 c en P3 individual y 1.065.000 c en P3 conjunta; 1.075.000 c en P4;
  y 2.020.000 c en P5.
- **Lectura alternativa:** exigiría identificar una norma aragonesa que aprobara
  otros importes. No se ha encontrado ese precepto en la fuente fijada; no se
  ha inventado una cuantía alternativa. Efecto de la lectura adoptada frente a
  la plantilla estatal: **0 c** en el mínimo; una variación hipotética de la
  cuantía no es cuanticable sin la norma que la fije.

En P3 individual se prorratea el mínimo por descendientes entre los dos
progenitores (art. 61.1); en la conjunta se aplica el mínimo de la unidad. En
P5 se incluye el mínimo del ascendiente de 78 años, el incremento por edad y el
mínimo por discapacidad del 45 %; no se añade asistencia por tercera persona
porque el perfil dice expresamente que no la necesita.

## 3. P4: nacimiento en municipio pequeño y guardería

### 3.1 Art. 110-16: hecho autonómico añadido y efecto si no se acredita

**Texto literal:** el art. 110-16.1.a) fija 100 € por el primer hijo y 150 € por
el segundo, «No obstante, esta deducción será de 200 y 300 euros,
respectivamente, cuando la cantidad resultante de la suma de la base imponible
general y la base imponible del ahorro no sea superior a 35.000 euros en
declaración conjunta y 23.000 euros en declaración individual». El apartado 2
exige haber residido «en el año del nacimiento y en el anterior en municipios
aragoneses cuya población de derecho sea inferior a 10.000 habitantes».

El perfil estatal solo dice que es madre soltera y que su hijo nació el
15-03-2026. Para no decidir en silencio un requisito autonómico, se añaden y se
dicen expresamente en `descripcion_hechos` estos supuestos de perfil: municipio
de 8.000 habitantes, residencia en el mismo municipio durante 2025 y 2026, y
nacimiento del primer hijo en 2026. La BI general + ahorro es 2.263.847 c
(22.638,47 €), inferior a 23.000 €.

- **Lectura primaria adoptada:** requisitos acreditados; deducción **20.000 c
  (200 €)** en `ara_110_16_nacimiento_primer_hijo`.
- **Lectura alternativa:** si no se acreditara el municipio o la residencia
  previa, la deducción sería 0. Efecto aislado en la cuota diferencial de P4:
  **+20.000 c (200 €)**; pasaría de −222.255 c a −202.255 c, sin otros cambios.

No se aplica el incremento del régimen de fiscalidad diferenciada a este
artículo: el art. 160-2 no lo incluye en su lista.

### 3.2 Art. 110-17 y disposición adicional segunda: guardería

**Texto literal:** el art. 110-17.1 permite deducir «el 15 por 100 de las
cantidades satisfechas [...] por los gastos de custodia de hijos menores de 3
años en guarderías o centros de educación infantil, con un máximo de 250 euros
por cada hijo». Exige que la suma de bases liquidables sea inferior a 35.000 €
en individual y que la base imponible del ahorro no supere 4.000 €. El apartado
4 exige centro autorizado. La disposición adicional segunda condiciona los pagos a
tarjeta, transferencia, cheque nominativo o ingreso bancario.

Se añaden como hechos autonómicos expresos la autorización del centro, el pago
trazable y la condición de menor de 3 años; el gasto ya existente es 341.200 c.
La BL general + ahorro es 2.263.847 c y la del ahorro es 0.

- **Cálculo primario:** 15 % × 341.200 = 51.180 c, limitado a **25.000 c
  (250 €)**. No es el año en que el hijo cumple 3 años, por lo que no se aplica
  el límite de 125 € del apartado 3.
- **Alternativa si fallara la autorización o la trazabilidad:** 0 c; efecto
  aislado **+25.000 c (250 €)** en la cuota diferencial.
- **Fiscalidad diferenciada no acreditada:** los arts. 160-1 y 160-2 exigen, entre
  otros requisitos, residencia en determinados asentamientos, índice sintético
  inferior a 100 y permanencia durante el año y los cuatro siguientes. El perfil
  no los declara. Si se acreditaran todos, el límite del art. 110-17 se
  incrementaría un 20 %: la deducción pasaría de 25.000 c a **30.000 c**, es
  decir, **−5.000 c (50 €)** en la cuota. La deducción adicional de residencia
  del art. 160-2.8 podría ser otros 60.000 c si también se cumplieran sus
  requisitos de asentamiento de riesgo extremo, bases y permanencia; no se ha
  aplicado porque esos hechos no constan. Efecto de la lectura adoptada frente a no aplicar
  ese régimen: **0 c**.

## 4. P5: cuidado de persona dependiente

**Texto literal (art. 110-5):** el cuidado de personas dependientes que convivan
«al menos durante la mitad del periodo impositivo» da derecho a 150 €. La letra
a) incluye al «ascendiente mayor de 75 años» y al ascendiente o descendiente con
discapacidad igual o superior al 65 %; la b) excluye rentas anuales, excluidas
las exentas, superiores a 8.000 €; la c) exige que BI general + ahorro menos el
mínimo del contribuyente y el de descendientes no supere 21.000 € en individual;
la d) regula el prorrateo y la preferencia por el parentesco más cercano.

Hechos estatales y autonómicos expresos: abuelo de 78 años, convivencia todo el
año, pensión de 720.000 c (7.200 €), y madre como única contribuyente con derecho.
La base menos mínimo personal y de descendientes es
3.396.094 − (555.000 + 240.000 + 270.000 + 400.000) = **1.931.094 c**, por debajo
de 2.100.000 c. La discapacidad del 45 % no es necesaria para esta deducción por
la edad, y no se alcanza el 65 % de discapacidad.

- **Lectura primaria adoptada:** **15.000 c (150 €)** en
  `ara_110_5_cuidado_dependiente`.
- **Alternativa si existiera otro contribuyente con derecho preferente o no se
  acreditara la convivencia/rentas:** 0 c; efecto aislado **+15.000 c (150 €)**
  en P5.
- **Fiscalidad diferenciada:** no acreditada. Si lo estuviera, el art. 160-2.4
  elevaría la cuantía a 300 €: efecto alternativo **−15.000 c (150 €)**. La
  deducción de residencia del art. 160-2.8 podría añadir 60.000 c si se cumplieran
  todos sus requisitos; no se aplica por no constar los hechos de asentamiento y
  permanencia.

## 5. P6: alquiler ordinario frente a dación en pago y vivienda social

**Texto literal (art. 110-12):** solo en los supuestos de arrendamiento
vinculados a las operaciones de dación en pago del art. 121-10 se deduce el 10 %
de las cantidades satisfechas, con base máxima de 4.800 €; exige BI general +
ahorro ≤ 15.000 € en individual y depósito de la fianza. El art. 110-13 se
refiere al contribuyente que «haya puesto una o más viviendas a disposición de la
Administración» y su base es la cuota derivada de rendimientos netos de capital
inmobiliario de esas viviendas.

El perfil es arrendatario de un alquiler ordinario y no declara dación en pago;
su BI es 2.187.654 c (21.876,54 €), superior a 15.000 €. No pone viviendas a
disposición de la Administración ni declara rendimientos de capital inmobiliario.

- **Lectura primaria adoptada:** `ara_110_12_alquiler_dacion_pago = 0` y
  `ara_110_13_vivienda_social = 0`.
- **Alternativa cuantificada solo como sensibilidad:** si se cumplieran todos los
  requisitos del art. 110-12, la deducción sería 10 % × 4.800 € = **48.000 c
  (480 €)**. Con la BI actual seguiría siendo 0 aunque cambiara solo la
  calificación del contrato; no se ha alterado la BI para fabricar un resultado.

## 6. P7: DT 18.ª y deducciones de vivienda

**Texto literal (art. 78.2.a) LIRPF en redacción de 2012, vía DT 18.ª.2):** «Si
la Comunidad Autónoma no hubiese aprobado los porcentajes a que se refiere el
apartado anterior, serán de aplicación los siguientes: a) Con carácter general el
7,5 por ciento».

En el TR fijado no se ha localizado un porcentaje propio para el tramo
autonómico de la DT 18.ª. Los arts. 110-7 y 110-10 regulan supuestos distintos
(víctimas del terrorismo con vivienda nueva protegida; vivienda rural para
menores de 36 años y primera vivienda), no un porcentaje general sustitutivo.

- **Lectura primaria adoptada:** 7,5 % supletorio sobre la base limitada a
  904.000 c: **67.800 c (678 €)** en `deduccion_vivienda_habitual_dt18_autonomica`.
- **Alternativa si se aprobara un porcentaje propio no contenido en la fuente:**
  cada punto porcentual sobre 904.000 c cambia el resultado en **9.040 c
  (90,40 €)**. Si el porcentaje fuera 0, el efecto sería **+67.800 c** en P7.
- **Arts. 110-7 y 110-10:** 0 c. P7 tiene 47 años, adquirió en 2011, la vivienda
  no es protegida y no se acreditan víctima del terrorismo, vivienda rural ni
  primera vivienda con los demás requisitos. No se ha convertido la DT 18.ª en
  una deducción rural por analogía.

## 7. P8: donativo ecológico/I+D frente a deducción general

**Texto literal (art. 110-6):** deducción del 20 % de donaciones dinerarias
puras y simples, hasta el 10 % de la cuota íntegra autonómica, cuando se hagan a
las entidades públicas o a entidades de los arts. 2 y 3 de la Ley 49/2002 «cuyo
fin exclusivo o principal [...] sea la defensa del medio ambiente o la
investigación y el desarrollo científico y técnico y se hallen inscritas en los
correspondientes registros de la Comunidad Autónoma de Aragón».

El perfil declara un donativo de 40.000 c a una entidad de la Ley 49/2002, sin
fidelidad, y se añade expresamente que no está inscrita en el registro aragonés
y que su fin no es exclusivo ecológico ni de I+D; sí se aporta certificación.

- **Lectura primaria adoptada:** `ara_110_6_donaciones_ecologicas_id = 0`.
  Se conserva la parte autonómica de la deducción general del art. 68.3:
  **13.000 c**, separada de esta deducción específica.
- **Alternativa si se cumplieran el registro y la finalidad:** 20 % × 40.000 = **8.000 c
  (80 €)** antes del límite del 10 % de la cuota. El 10 % de la CI autonómica de
  P8 es 38.737 c, por lo que no recortaría; efecto aislado **−8.000 c** en la
  cuota diferencial.

## 8. Gastos escolares, clases y formación: no se inventan bases

Los arts. 110-11, 110-21 y 110-22 exigen cantidades satisfechas y, en su caso,
factura u otro medio admitido; la disposición adicional segunda exige además un
medio de pago trazable. P3 y P5 tienen descendientes en edad escolar, pero el
perfil no declara gastos ni facturas. Se adopta **0 c**, no una estimación.

- P3-A y P3-conjunta además superan los límites de BI del art. 110-11/21; P3-B
  (BI 645.937 c) quedaría dentro del primer tramo, pero sigue sin base documental.
  Como sensibilidad, no como resultado, dos descendientes podrían alcanzar como
  máximo 10.000 c en libros y 20.000 c en clases en P3-B si se aportaran gastos
  suficientes y facturas; no se han añadido esos hechos.
- P5 supera los 30.000 € de BI individual para familia numerosa
  (3.396.094 c), por lo que los arts. 110-11/21/22 son 0 incluso antes de examinar
  la falta de gastos. No hay descendiente con discapacidad ≥ 65 %; la discapacidad
  del 45 % es del ascendiente.
- P4 no declara gastos escolares del hijo menor de 3 años; no se trasladan los
  341.200 c de guardería a libros o clases.

Efecto adoptado: **0 c**. Efecto de una alternativa con gastos no declarados: no
cuanticable sin facturas; las sensibilidades anteriores no son derechos
acreditados.

## 9. Matriz de revisión de todas las deducciones aragonesas

| Precepto | Perfil(es) que lo rozan | Resultado adoptado y motivo |
|---|---|---|
| 110-2, tercer hijo/sucesivos | P3, P4, P5 | 0 c: no hay nacimiento/adopción del tercer hijo en 2026; P4 es el primero y P3/P5 tienen hijos de años anteriores. |
| 110-3, hijo con discapacidad | P4, P5 | 0 c: no hay hijo nacido/adoptado en 2026 con discapacidad ≥ 33 %; en P5 la discapacidad es del abuelo. |
| 110-4, adopción internacional | Ninguno | No activada: ningún perfil declara adopción internacional. |
| 110-5, dependiente | P4, P5 | P4: 0 c, el hijo no es ascendiente > 75 ni persona con discapacidad ≥ 65 %; P5: **15.000 c**, requisitos del abuelo cumplidos. |
| 110-6, donaciones ecológicas/I+D | P8 | 0 c: faltan registro aragonés y finalidad exclusiva/principal; sensibilidad 8.000 c si se cumplieran. |
| 110-7, víctimas del terrorismo | P7 | 0 c: no se declara la condición ni vivienda nueva protegida. |
| 110-8 y 110-9, inversiones | Ninguno | No activadas: no hay suscripciones/inversiones declaradas. |
| 110-10, vivienda rural | P7 | 0 c: 47 años (exige < 36), adquisición en 2011 y requisitos rurales/primera vivienda no acreditados. |
| 110-11, libros/material | P3, P4, P5 | 0 c: no hay gastos/facturas; además límites de BI en P3-A/conjunta y P5. |
| 110-12, alquiler con dación en pago | P6 | 0 c: alquiler ordinario y BI > 15.000 €; sensibilidad 48.000 c solo si se cumplieran todos los requisitos. |
| 110-13, vivienda social | P6 | 0 c: el perfil es arrendatario, no propietaria que cede viviendas a la Administración; no hay base de capital inmobiliario. |
| 110-14, mayores de 70 | P1, P2 (y revisión del resto) | 0 c: contribuyentes de 38 y 34 años; ningún declarante del resto tiene ≥ 70. El abuelo de P5 no es el contribuyente. |
| 110-15, primas de salud | Ninguno | Artículo sin contenido en la fuente fijada. |
| 110-16, primer/segundo hijo | P3, P4, P5 | P4: **20.000 c** con los supuestos expresos de municipio/residencia; P3/P5: 0 c por no nacer hijos en 2026. |
| 110-17, guardería | P3, P4, P5 | P4: **25.000 c**; P3/P5: 0 c, hijos mayores de 3 años y/o ausencia de gasto de guardería. |
| 110-18 | Ninguno | Derogado en la fuente fijada. |
| 110-19, economía social | Ninguno | No activada: no hay aportaciones declaradas. |
| 110-20, transporte | Ninguno | No activada: no hay abonos declarados y la norma condiciona su aplicación al reglamento de acceso/control no acreditado. |
| 110-21, clases de apoyo | P3, P5 | 0 c: no hay gastos/facturas; P5 además supera el límite de BI. |
| 110-22, formación con discapacidad | P5 | 0 c: no hay descendiente menor con discapacidad ≥ 65 % ni gasto de formación. |
| 160-1/160-2, fiscalidad diferenciada | P4, P5 y revisión general | No aplicada: faltan asentamiento, índice y permanencia. Efectos hipotéticos detallados en §§3–4; adoptada 0 c. |
| Disposición adicional segunda | P4 y gastos escolares | Pago trazable acreditado solo para la guardería de P4; no se presumen pagos de otros gastos. |

## 10. Doble cálculo y redondeo

Se han calculado las 11 declaraciones por (i) las especificaciones jurídicas y
el generador con `Decimal` y (ii) un segundo script independiente (fuera del repositorio), que reproduce
proceduralmente la cadena desde `hechos`, sin evaluar los árboles `calculo`.
El segundo camino termina con **0 errores** en los pasos comprobados y en los
resultados finales.

Como comprobación adicional, la acumulación de tramos desde cero difiere de la
cuota publicada en **+1 c** en P7 y P8 autonómicas (399.356 frente a 399.355 y
387.370 frente a 387.369, respectivamente, en el sentido publicado menos
acumulado). Se adopta la **cuota publicada** del tramo, conforme a la convención
v2; no se ajusta ningún resultado para hacerlo coincidir con el acumulativo.
`python3 tests/declaraciones_tipo/2026/verificar.py` pasa después de la
generación.
