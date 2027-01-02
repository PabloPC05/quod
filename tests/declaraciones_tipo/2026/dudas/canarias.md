
Documento propio de la comunidad; no modifica `DUDAS.md` ni `README.md`.
Los importes se expresan en céntimos (`c`; 100 c = 1 €). La fuente fijada es
`sources/ccaa/2026/canarias/BOC-j-2009-90008.md`, SHA-256
`b71d656a2249fa546705f1b0e20709211922f93bef955e91dd2bcbbc985d4d05`.

## 1. Vigencia, consolidación y límite del contraste documental

La cabecera del fichero declara `last_updated: "2026-01-01"`,
`source_updated_at: "2026-08-14T07:13:14Z"`, `status: "in_force"` y
`consolidation_status: "Desactualizado"`, con la advertencia de que el texto
consolidado es meramente informativo. Se ha contrastado la consolidación oficial
del BOE el 02-01-2027: identifica como última actualización la publicada el
29-12-2025, en vigor desde el 01-01-2026, y muestra una actualización en proceso.

- La Ley 9/2025, de 23 de diciembre (BOE-A-2026-7560), incorporada en el texto,
  modifica los preceptos del IRPF con efectos desde el 01-01-2025. Esas
  redacciones —incluidos los límites de 46.455/61.770 €, la escala y los
  mínimos— son las usadas para 2026.
- El Decreto-ley 1/2025 (BOE-A-2025-7592) modifica los arts. 15 ter, 16,
  16 quater y 18 con efectos desde el 01-01-2024; también está incorporado.
- La referencia posterior BOC-j-2026-90221, por Decreto-ley 5/2026, de 27 de
  julio, afecta al art. 37, relativo a documentos notariales en el Impuesto
  sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, no al
  capítulo del IRPF. Efecto identificado en estas declaraciones: **0 c**.
- **Limitación no resuelta:** la marca «Desactualizado» impide afirmar que la
  copia fijada sea una consolidación completa a 31-12-2026. No se ha localizado
  otra modificación del capítulo de IRPF con efectos en 2026, pero esta
  comprobación negativa no sustituye a una consolidación oficial cerrada.

El Manual práctico localizado es de **Renta 2025**, con páginas actualizadas en
marzo, abril y septiembre de 2026; no se ha localizado el Manual de Renta 2026.
Se usa solo como criterio interpretativo documentado. Los importes se calculan
desde la ley fijada, no desde resúmenes de buscadores ni fuentes secundarias.
La disposición adicional cuarta contiene mejoras exclusivamente para 2022 y
2023 y no se aplica a 2026.

## 2. Escala autonómica y mínimos propios

El art. 18 bis publica siete tramos. Se conserva la cuota publicada de cada
tramo más el tipo sobre el exceso, conforme al formato v2. Las seis uniones
recomponen exactamente la cuota publicada siguiente, con diferencia **0 c**:

| Unión | Recálculo | Cuota publicada siguiente | Diferencia |
|---|---:|---:|---:|
| 13.748,00 € | 1.237,32 € | 1.237,32 € | 0 c |
| 19.422,00 € | 1.889,83 € | 1.889,83 € | 0 c |
| 35.924,00 € | 4.200,11 € | 4.200,11 € | 0 c |
| 57.566,00 € | 8.203,88 € | 8.203,88 € | 0 c |
| 93.268,00 € | 16.593,85 € | 16.593,85 € | 0 c |
| 123.745,00 € | 24.213,10 € | 24.213,10 € | 0 c |

Por tanto, Canarias no necesita una excepción de escala ni otra modificación de
`verificar.py`.

El art. 18 quater sustituye las cuantías estatales: contribuyente 560.600 c;
descendientes 242.400/272.700/404.000/454.500 c; menor de 3 años +282.800 c;
ascendiente 116.200 c y >75 +141.400 c; discapacidad 303.000/909.000 c y
asistencia +303.000 c.

| Perfil | Cálculo | Mínimo autonómico |
|---|---|---:|
| P1, P2, P6, P7, P8 | contribuyente | 560.600 c |
| P3 individual | 560.600 + 242.400/2 + 272.700/2 | 818.150 c |
| P3 conjunta | 560.600 + 242.400 + 272.700 | 1.075.700 c |
| P4 | 560.600 + 242.400 + 282.800 | 1.085.800 c |
| P5 | 560.600 + 242.400 + 272.700 + 404.000 + 116.200 + 141.400 + 303.000 | 2.040.300 c |

En P3 individual se prorratea y redondea cada descendiente por separado; en
conjunta se aplica el mínimo de la unidad. En P4 no hay prorrateo porque el otro
progenitor no consta. En P5 no se añade asistencia: el abuelo tiene un 45 % de
discapacidad, no un 65 %, y el perfil declara expresamente que no necesita
ayuda de terceras personas.

El art. 17 define «renta» como base imponible general más base imponible del
ahorro. Por eso los límites de renta usan `base_imponible_general`, no la base
liquidable posterior a la reducción del plan de pensiones. El art. 4 ter, en
cambio, dice expresamente «base liquidable» y usa `base_liquidable_general`.

## 3. P7: acumulación de la DT 18.ª y del art. 14; base y límite

**Textos literales.** El art. 14 comienza: «Sin perjuicio de la aplicación en el
tramo autonómico de la deducción por inversión en vivienda habitual contemplada
en la normativa estatal del impuesto [...]», y después «se establece una
deducción» del 5 % o 3,5 % —5,5 % o 4 % para menores de 40 años— con «base
máxima [...] de 6.000 euros anuales». El art. 14 quater dispone: «El importe de
las deducciones previstas en los artículos 6, 14, 14-bis y 14-ter [...] no podrá
superar el 15 por 100 de la cuota íntegra autonómica». El Manual estatal de DT
18.ª mantiene los arts. 67.1, 68.1, 70.1, 77.1 y 78 en redacción de 2012 «sin
perjuicio de los porcentajes de deducción» autonómicos. El Manual canario trata
el art. 14 como una deducción autonómica separada.

- **Lectura adoptada:** acumulación. Se conserva el 7,5 % estatal y el 7,5 %
  autonómico supletorio de la DT 18.ª y se añade el art. 14 canario. La fórmula
  «sin perjuicio», la regulación separada en el Manual y la enumeración cerrada
  del art. 14 quater —que no incluye la DT 18.ª— apoyan esa lectura. No se
  sustituye silenciosamente el paso `deduccion_vivienda_habitual_dt18_autonomica`.
- **Base adoptada del art. 14:** `min(1.053.648, 600.000) = 600.000 c`. La BI
  general + ahorro es 3.655.944 c y el contribuyente tiene 47 años: tipo 3,5 %.
  Deducción: **21.000 c**. El límite del art. 14 quater es
  `red(15 % × 381.313) = 57.197 c`, que no recorta los 21.000 c. La DT 18.ª da
  67.800 c en cada tramo; el total autonómico es **88.800 c**.
- **Alternativa de omitir el art. 14:** total 67.800 c y CD 130.957 c; aumentaría
  la CD en **21.000 c** frente a la lectura adoptada (CD 109.957 c).
- **Alternativa sustitutiva —solo art. 14 en el tramo autonómico—:** total
  21.000 c y CD 177.757 c; efecto **+67.800 c**. Se rechaza por el «sin
  perjuicio» expreso y porque la DT 18.ª estatal no desaparece por una norma
  autonómica adicional.
- **Base DT 18.ª de 904.000 c no trasladada:** aplicar el 3,5 % a 904.000 c
  daría 31.640 c, pero vulnera el máximo específico de 600.000 c del art. 14.
  No es una lectura alternativa válida. Como control de sensibilidad, ese error
  aumentaría la deducción en **10.640 c** y reduciría la CD de 109.957 c a
  99.317 c.

| Lectura P7 | Deducciones autonómicas | Cuota líquida autonómica | CD |
|---|---:|---:|---:|
| **DT 18.ª autonómica + art. 14 (adoptada)** | 88.800 c | 292.513 c | **109.957 c** |
| Solo DT 18.ª autonómica | 67.800 c | 313.513 c | 130.957 c |
| Art. 14 sustitutivo de la DT 18.ª autonómica | 21.000 c | 360.313 c | 177.757 c |

## 4. P4: cotizaciones de empleada de hogar, guardería y art. 18.2

### 4.1 Base del art. 16 quinquies

**Texto literal:** el art. 16 quinquies.1 permite deducir «un 20 % de las
cantidades satisfechas [...] por las cuotas a la Seguridad Social» y el apartado
3 atribuye «las cuotas satisfechas [...] íntegramente al contribuyente que figura
como empleador». El manual de presentación de la AEAT, página 10.5.26
actualizada el 16-03-2026, dice en «Cumplimentación»: «Consignará el importe
total de las cotizaciones satisfechas».

- **Lectura adoptada:** base 215.444 c, que son las cuotas totales ingresadas
  declaradas en el perfil; 20 % = 43.088,80 c, redondeados HALF_UP a **43.089 c**.
  El máximo de 50.000 c no recorta. El hecho `can_base_cuotas_totales=1` hace
  visible esta lectura.
- **Lectura restrictiva alternativa:** usar solo la cuota a cargo de la
  empleadora, 184.230 c; 20 % = **36.846 c**. La diferencia bruta es **6.243 c**.

| P4 | Art. 10 | Art. 11 ter | Art. 12 | Art. 16 quinquies | Total | CL autonómica | CD |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Cuotas totales (adoptada)** | 26.500 | 13.300 | 53.000 | 43.089 | 135.889 | 403 | **−317.993 c** |
| Solo cuota de la empleadora | 26.500 | 13.300 | 53.000 | 36.846 | 129.646 | 6.646 | −311.750 c |

La CI autonómica es 136.292 c. En ambas lecturas el total cabe en la cuota; no
hay exceso sin efecto. La diferencia neta en CD es **+6.243 c** con la lectura
restrictiva.

### 4.2 Acumulación de cuidados y art. 18.2

**Texto literal:** «Sobre un mismo bien, por parte de un mismo contribuyente, no
se podrá aplicar más de una de las deducciones previstas en el presente
capítulo». El art. 12 grava gastos de custodia en guardería justificados con
factura; el art. 16 quinquies grava cuotas de Seguridad Social de un trabajador
del Sistema Especial. Son bases y hechos distintos, no dos deducciones sobre un
mismo bien patrimonial. El índice oficial de presentación las tramita como
deducciones separadas y no declara incompatibilidad entre ellas.

- **Lectura adoptada:** pueden acumularse el nacimiento, la monoparentalidad, la
  guardería y las cuotas de hogar. Los dos primeros son hechos personales; los
  dos últimos recaen sobre prestaciones y cotizaciones diferentes. No se ha
  encontrado una regla que convierta al hijo en el «mismo bien» a estos efectos.
- **Sensibilidad si se impusiera una incompatibilidad sobre el mismo cuidado:**
  la ley no da prioridad para elegir cuál excluir. Excluir el art. 12 aumentaría
  la CD en **53.000 c** (CD −264.993 c); excluir el art. 16 quinquies la
  aumentaría en **43.089 c** (CD −274.904 c). No se adopta ninguna de esas
  exclusiones.

### 4.3 Guardería: no se prorratea por nacimiento

**Texto literal:** el art. 12.1 concede el 18 % con «máximo de 530 euros
anuales por cada descendiente». El apartado 3 solo ordena calcular «la deducción
y el límite [...] de forma proporcional al número de meses» en el periodo en que
«el niño cumpla los 3 años». El art. 2.2 remite las circunstancias personales y
familiares a la fecha de devengo salvo disposición expresa.

El hijo nació el 15-03-2026, es menor de 3 años a 31-12-2026 y cumplirá 3 en
2029. Hay factura, centro autorizado, NIF, pago y convivencia; la BI es
22.638,47 €, inferior a 46.455 €. La base es 341.200 c: 18 % = 61.416 c, topada
a **53.000 c**. No hay otro contribuyente con derecho que obligue a prorratear.

- **Lectura adoptada:** tope anual completo de 53.000 c; los 9 meses de gasto lo
  son para el incremento estatal de maternidad, no para prorratear el tope
  autonómico por nacimiento.
- **Alternativa rechazada:** prorratear el tope por 9/12 daría 39.750 c y
  aumentaría la CD en **13.250 c**, de −317.993 c a −304.743 c. El precepto no
  contiene ese prorrateo por nacimiento.

## 5. P5: familia numerosa, monoparentalidad y discapacidad del ascendiente

**Texto literal del art. 13:** 597 € para familia numerosa general y 796 € para
la especial; los importes de 1.326/1.459 € se aplican «cuando alguno de los
cónyuges o descendientes a quienes sea de aplicación el mínimo personal y
familiar [...] tenga [...] discapacidad igual o superior al 65 %».

- **Lectura adoptada:** **59.700 c**. El título general está vigente a devengo y
  la madre convive con los tres hijos; el otro progenitor no convive, por lo que
  no hay prorrateo. El abuelo es ascendiente, tiene un 45 % y no es cónyuge ni
  descendiente: no activa el importe incrementado. Aplicar por error 1.326 €
  añadiría **72.900 c** de deducción y reduciría la CD de −440.242 c a
  −513.142 c.
- El art. 11 ter permite expresamente convivir con «ascendientes que generen el
  derecho a la aplicación del mínimo por ascendientes». El abuelo de 78 años,
  con pensión de 7.200 € y sin declaración, genera ese mínimo. Se aplica por
  tanto la deducción monoparental de **13.300 c**, con 365 días de convivencia.
  Ignorar la excepción aumentaría la CD en **13.300 c**, hasta −426.942 c.
- El art. 16 quater queda en **0 c**: exige discapacidad >=65 % para los 600 €
  por dependiente y ayuda de terceras personas para el 20 % de cuotas de hogar.
  El abuelo tiene un 45 % y el perfil niega esa ayuda. Aplicar indebidamente los
  600 € reduciría la CD en **60.000 c**. Tampoco se inventan cuotas de hogar.

El total autonómico adoptado es **73.000 c**, la CL autonómica **116.811 c** y
la CD **−440.242 c**; no hay exceso por el art. 18.1.

## 6. P6: alquiler de vivienda habitual

**Texto literal del art. 15:** 24 % con máximo de 740 €, elevado a 760 € si el
contribuyente tiene menos de 40 años o 75 o más; rentas <=46.455 € —incremento de
15.315 € en conjunta—; alquiler superior al 10 % de las rentas; vivienda habitual
en la que resida «por un plazo superior a un año»; y declaración del NIF del
arrendador, referencia catastral y canon anual.

- **Lectura adoptada en los dos criterios:** base 840.000 c; 24 % = 201.600 c,
  topado a **76.000 c** por tener 29 años. La BI general + ahorro es 21.876,54 €;
  el alquiler de 8.400 € supera el 10 % de esa renta (2.187,654 €). El contrato
  comenzó el 01-09-2024 y la residencia supera un año. Se añaden expresamente el
  NIF, la referencia catastral, el canon, la titularidad y la ausencia de
  subvenciones exentas.
- Usar por error el tope general de 740 € aumentaría la CD en **2.000 c**:
  criterio A de 64.913 c a 66.913 c y criterio B de −19.087 c a −17.087 c.
- El art. 15 bis queda en **0 c** porque no existe dación en pago. Los arts. 15
  ter, 15 quater y 16 están pensados para arrendadores o puesta de inmuebles en
  el mercado y también quedan en cero: el perfil es arrendatario y no declara
  rendimientos inmobiliarios, primas de crédito ni inmuebles arrendados.

La CL autonómica es **96.893 c** en ambos criterios. Las CD son **64.913 c** en
A y **−19.087 c** en B; la diferencia de 84.000 c procede exclusivamente del
criterio estatal pendiente, no de Canarias.

## 7. P8: donativo general y deducción adicional del art. 4 ter

**Texto literal:** el art. 4 ter.1 permite aplicar «una deducción adicional a la
prevista en el artículo 68.3» con un 20 % hasta 150 € y un 15 % sobre el resto;
con fidelidad, el exceso tributa al 17,5 %. El apartado 2 limita la base al 10 %
de la base liquidable. El apartado 3 la hace incompatible con los arts. 3 y 4
bis solo para las mismas cantidades aportadas a los mismos beneficiarios.

- **Lectura adoptada:** se conserva la parte autonómica general de **13.000 c**
  y se añaden `20 % × 15.000 + 15 % × 25.000 = 6.750 c` del art. 4 ter. No hay
  fidelidad a la misma entidad en 2024/2025, por lo que no se usa el 17,5 %. La
  base de 40.000 c está muy por debajo del 10 % de la BLG de 3.921.437 c. Total
  autonómico: **19.750 c**; CL autonómica **348.052 c**; CD **−118.670 c**.
- Omitir la deducción adicional aumentaría la CD en **6.750 c**, hasta
  −111.920 c. Aplicar por error el 17,5 % al exceso daría 7.375 c en lugar de
  6.750 c y reduciría la CD en **625 c**, hasta −119.295 c.
- Arts. 3, 4 y 4 bis: **0 c**. No se acredita finalidad ecológica exclusiva e
  inscripción en los registros canarios (art. 3), donación a patrimonio histórico
  canario (art. 4) ni destinatario/finalidad cultural, deportiva, de investigación
  o docencia (art. 4 bis). No se exige incorrectamente el registro ecológico para
  el art. 4 ter, que se basa en las entidades de la Ley 49/2002.

## 8. Límite global y excesos sin efecto

El art. 18.1 dice que la suma de deducciones «en ningún caso podrá superar el
importo» de la CI autonómica. Se calcula el total y después
`max(0, CI autonómica − deducciones)`, sin crear arrastres no previstos.

| Declaración | Deducciones calculadas | CI autonómica | Aplicadas en 2026 | Exceso sin efecto |
|---|---:|---:|---:|---:|
| P1 | 0 c | 263.584 c | 0 c | 0 c |
| P2 | 0 c | 60.251 c | 0 c | 0 c |
| P3-A | 0 c | 216.231 c | 0 c | 0 c |
| P3-B | 0 c | 0 c | 0 c | 0 c |
| P3-conjunta | 0 c | 369.198 c | 0 c | 0 c |
| P4 | 135.889 c | 136.292 c | 135.889 c | 0 c |
| P5 | 73.000 c | 189.811 c | 73.000 c | 0 c |
| P6-A/B | 76.000 c | 172.893 c | 76.000 c | 0 c |
| P7 | 88.800 c | 381.313 c | 88.800 c | 0 c |
| P8 | 19.750 c | 367.802 c | 19.750 c | 0 c |

## 9. Revisión cruzada de todas las deducciones del capítulo

**A** = aplicada con importe no nulo; **D** = deducción rozada por los hechos y
descartada por el motivo indicado; **—** = no se declaran los hechos
constitutivos y la base es cero, sin inventar gastos, facturas, títulos,
discapacidades, viviendas, inversiones o traslados. Los pasos `can_*` de los
JSON desarrollan los motivos principales. Esta matriz cubre los arts. 3 a 16
quinquies y las partes autonómicas conservadas de la normativa estatal.

| Artículo / deducción | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
|---|---|---|---|---|---|---|---|---|
| 3. Donaciones ecológicas | — | — | — | — | — | — | — | D: sin fin ecológico exclusivo ni registro canario |
| 4. Patrimonio histórico | — | — | — | — | — | — | — | D: donativo no destinado a patrimonio histórico canario |
| 4 bis. Fines culturales/deportivos/I+D/docencia | — | — | — | — | — | — | — | D: destinatario y finalidad no acreditados |
| 4 ter. Entidades sin ánimo de lucro | — | — | — | — | — | — | — | **A: 6.750 c**, adicional a los 13.000 c generales |
| 5. Requisitos de donativos 3/4/4 bis | — | — | — | — | — | — | — | D: no procede ninguna de esas tres bases |
| 6. Restauración de bienes de interés cultural | — | — | — | — | — | — | D: sin bien inscrito, autorización ni obras | — |
| 7. Educación superior | — | — | D: hijos de 8/5, sin estudios superiores | D: hijo menor de 3 | D: hijos de 12/9/7, sin estudios superiores | — | — | D: hijos no conviven ni generan mínimo; sin curso/traslado |
| 7 bis. Estudios no superiores | — | — | D: sin gastos ni facturas | D: la factura de custodia no acredita libros, transporte, uniforme o comedor | D: sin gastos ni facturas | — | — | D: sin descendiente con mínimo y sin facturas |
| 8. Traslado entre islas | — | — | — | — | — | — | — | — |
| 9. Acciones de nuevas entidades | — | — | — | — | — | — | D: préstamo hipotecario, no acciones | D: plan de pensiones, no acciones |
| 10. Nacimiento/adopción | — | — | D: no nace/adopta un hijo en 2026 | **A: 26.500 c** | D: hijos de 12/9/7 | — | — | D: hijos de 17/20; no nacimiento ni convivencia |
| 11. Discapacidad del contribuyente / >65 | D: 38 años, sin discapacidad acreditada | D: 34 años, sin discapacidad acreditada | D: 41/39 años, sin discapacidad acreditada | D: 32 años, sin discapacidad acreditada | D: la persona discapacitada es el ascendiente, no la contribuyente; 40 años | D: 29 años, sin discapacidad acreditada | D: 47 años, sin discapacidad acreditada | D: 52 años, sin discapacidad acreditada |
| 11 bis. Acogimiento de menores | — | — | D: hijos propios, no acogidos | D: hijo propio, no acogido | D: hijos propios, no acogidos | — | — | — |
| 11 ter. Monoparentalidad | — | — | D: conviven ambos cónyuges | **A: 13.300 c** | **A: 13.300 c**, excepción de ascendiente con mínimo | — | — | D: los hijos viven con su madre |
| 12. Guardería | — | — | D: hijos de 8/5, mayores de 3 | **A: 53.000 c** | D: hijos de 12/9/7 | — | — | D: hijos de 17/20 y sin convivencia |
| 13. Familia numerosa | — | — | D: dos hijos sin discapacidad y sin título | D: un hijo y sin título | **A: 59.700 c**, categoría general | — | — | D: sin título y sin convivencia |
| 14. Inversión en vivienda habitual | — | — | — | — | — | D: arrendatario, sin adquisición | **A: 21.000 c**, adicional a DT 18.ª | — |
| 14 bis. Rehabilitación energética | — | — | — | — | — | D: no es propietaria ni hay obras | D: sin obras, certificados, facturas o pago trazable | — |
| 14 ter. Adecuación por discapacidad | — | — | — | D: sin discapacidad >=65 % ni obras | D: 45 % <65 % y sin obras/certificado | — | D: sin discapacidad >=65 % ni obras | — |
| 14 quater. Límite del 15 % | — | — | — | — | D: base cero | D: base cero | **A: límite 57.197 c, no vinculante** | — |
| 15. Alquiler de vivienda habitual | — | — | — | — | — | **A: 76.000 c en A y B** | D: paga préstamo, no alquiler | — |
| 15 bis. Alquiler vinculado a dación en pago | — | — | — | — | — | D: alquiler ordinario, sin dación | — | — |
| 15 ter. Gastos del arrendador | — | — | — | — | — | D: arrendatario, sin facturas de arrendador | D: sin inmueble arrendado | — |
| 15 quater. Seguro de crédito por impagos | — | — | — | — | — | D: arrendatario, sin prima ni rendimiento de arrendamiento | D: sin inmueble arrendado | — |
| 16. Puesta de viviendas en alquiler | — | — | — | — | — | D: no pone un inmueble en el mercado | D: no declara tal operación | — |
| 16 bis. Desempleados | D: sin desempleo; RIT >22.000 € | D: RIT en banda, pero trabaja con dos pagadores; sin desempleo >6 meses | D: B tiene RIT en banda, pero trabajo a tiempo parcial; sin desempleo; A/conjunta superan la banda | D: sin desempleo y RIT >22.000 € | D: sin desempleo y RIT >22.000 € | D: sin desempleo y RIT >22.000 € | D: sin desempleo y RIT >22.000 € | D: sin desempleo y RIT >22.000 € |
| 16 ter. Gastos de enfermedad | — | — | — | D: nacimiento sin facturas médicas declaradas | D: discapacidad sin facturas médicas declaradas | — | — | — |
| 16 quater. Dependiente con discapacidad | — | — | D: sin dependientes con discapacidad >=65 % | D: hijo sin discapacidad >=65 % | D: abuelo al 45 % y sin ayuda de terceros | — | — | D: hijos sin convivencia ni discapacidad acreditada |
| 16 quinquies. Empleados de hogar | — | — | D: descendientes y trabajo, pero sin contrato/cuotas declarados | **A: 43.089 c** | D: descendientes y trabajo, pero sin contrato/cuotas declarados | — | — | — |
| DT 18.ª, parte autonómica | — | — | — | — | — | — | **A: 67.800 c** | — |
| Art. 68.3, parte autonómica general | — | — | — | — | — | — | — | **A: 13.000 c** |

## 10. Resultados adoptados para el doble contraste

Estos son los valores que deben reproducir tanto los árboles `calculo` como el
segundo cálculo procedural; no se han obtenido del motor del repositorio.

| Declaración | CI autonómica | Deducciones autonómicas | CL autonómica | Cuota diferencial |
|---|---:|---:|---:|---:|
| P1 individual | 263.584 c | 0 c | 263.584 c | **203.195 c** |
| P2 individual | 60.251 c | 0 c | 60.251 c | **−25.322 c** |
| P3 individual_a | 216.231 c | 0 c | 216.231 c | **48.251 c** |
| P3 individual_b | 0 c | 0 c | 0 c | **−89.012 c** |
| P3 conjunta | 369.198 c | 0 c | 369.198 c | **275.958 c** |
| P4 individual | 136.292 c | 135.889 c | 403 c | **−317.993 c** |
| P5 individual | 189.811 c | 73.000 c | 116.811 c | **−440.242 c** |
| P6 individual_criterio_A | 172.893 c | 76.000 c | 96.893 c | **64.913 c** |
| P6 individual_criterio_B | 172.893 c | 76.000 c | 96.893 c | **−19.087 c** |
| P7 individual | 381.313 c | 88.800 c | 292.513 c | **109.957 c** |
| P8 individual | 367.802 c | 19.750 c | 348.052 c | **−118.670 c** |
