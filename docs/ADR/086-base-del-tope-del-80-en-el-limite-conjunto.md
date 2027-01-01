# ADR-086: Base del tope del 80 % en el límite conjunto de IP e ITSGF

- **Fecha:** 2027-01-01
- **Estado:** Aceptado
- **Artículos afectados:** Ley 19/1991, art. 31.uno.b), 31.uno.c) y 31.dos; Ley 38/2022, art. 3.Doce.1 y 3.Doce.2. Tickets `W5-IP-19` y `W5-IP-24`.
- **Fuentes:** `sources/ip_19_1991/2026/BOE-A-1991-14392.md`, líneas 568–580; `sources/ip_19_1991/2026/BOE-A-2022-22684.md`, líneas 335–341; Manual práctico de Patrimonio 2025 de la AEAT, ejemplo de J.B.A. (Toledo), pp. 75–76, edición web de 17/03/2026. ADR 003 §3.c.1 y §3.d; ADR 055 §3; ADR 067.

## Contexto y ambigüedad detectada

El art. 31.uno de la Ley 19/1991 dice literalmente:

> Uno. La cuota íntegra de este Impuesto conjuntamente con las cuotas del Impuesto sobre la Renta de las Personas Físicas, no podrá exceder, para los sujetos pasivos sometidos al impuesto por obligación personal, del 60 por 100 de la suma de las bases imponibles de este último. A estos efectos:
>
> b) No se tendrá en cuenta la parte del Impuesto sobre el Patrimonio que corresponda a elementos patrimoniales que, por su naturaleza o destino, no sean susceptibles de producir los rendimientos gravados por la Ley del Impuesto sobre la Renta de las Personas Físicas.
>
> c) En el supuesto de que la suma de ambas cuotas supere el límite anterior, se reducirá la cuota del Impuesto sobre el Patrimonio hasta alcanzar el límite indicado, sin que la reducción pueda exceder del 80 por 100.

El apartado dos añade:

> Dos. Cuando los componentes de una unidad familiar hayan optado por la tributación conjunta en el Impuesto sobre la Renta de las Personas Físicas, el límite de las cuotas íntegras conjuntas de dicho Impuesto y de la del Impuesto sobre el Patrimonio, se calculará acumulando las cuotas íntegras devengadas por aquéllos en este último tributo. En su caso, la reducción que proceda practicar se prorrateará entre los sujetos pasivos en proporción a sus respectivas cuotas íntegras en el Impuesto sobre el Patrimonio, sin perjuicio de lo dispuesto en el apartado anterior.

`IpIrpfJointLimit` aplicaba el 80 % a `adjusted_ip_gross_tax`, es decir, a la cuota después de excluir la parte correspondiente a bienes improductivos. La implementación planteaba dos cuestiones distintas: qué cuotas se comparan con el 60 % y sobre qué cuota se calcula el máximo de la reducción.

### Las dos lecturas

1. **Base ajustada.** La expresión «A estos efectos» y la letra b) propagan la exclusión a toda la letra c). El tope sería el 80 % de la cuota íntegra calculada después de restar la parte improductiva, individual o familiar.
2. **Base de la cuota íntegra.** La letra b) determina qué parte del IP se tiene en cuenta en la suma que se compara con el 60 %. La letra c) regula después la reducción efectiva de «la cuota del Impuesto sobre el Patrimonio», sin repetir esa exclusión, y el apartado dos manda acumular y prorratear por las «cuotas íntegras». El tope sería el 80 % de la cuota íntegra total, individual o familiar.

El texto aislado admite ambas lecturas; no impone de forma unívoca la base ajustada. Por tanto, la segunda lectura **no contradice la ley**. Es además la que hace expreso el criterio administrativo siguiente y la coherente con la referencia a cuotas íntegras del apartado dos.

## Criterio de la AEAT

Manual práctico de Patrimonio 2025, capítulo 5, «Límite de la cuota íntegra y cuota mínima del Impuesto sobre el Patrimonio», ejemplo de Don J.B.A., soltero y residente en Toledo, **pp. 75–76** (la ficha del caso registra la página inicial 75):

<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/patrimonio-2025/c-5-determinacion-cuota-ingresar/limite-cuota-integra-cuota-minima-patrimonio/ejemplo.html>

PDF del mismo Manual: <https://sede.agenciatributaria.gob.es/static_files/Sede/Biblioteca/Manual/Practicos/Patrimonio/Patrimonio-2025/ManualPatrimonio2025_es_es.pdf>, SHA-256 `4118c72f46b499a0352c16e5efaf969a18924474fab564b2552afdb7f1b06bd0`.

La solución separa expresamente las dos magnitudes:

- «Cuota Impuesto sobre el Patrimonio susceptible de limitación (112.354,37 – 3.511,07) = 108.843,30».
- Suma de cuotas IRPF e IP: `12.597 + 108.843,30 = 121.440,30`.
- Límite del 60 %: `30.600,00`; reducción teórica: `121.440,30 – 30.600,00 = 90.840,30`.
- «Límite máximo de reducción de la cuota íntegra Patrimonio: **(80% s/112.354,37) = 89.883,50**».
- Cuota resultante: `112.354,37 – 89.883,50 = 22.470,87`.

La AEAT excluye 3.511,07 € al comparar con el 60 %, pero aplica el 80 % a los 112.354,37 € de la cuota íntegra. Con la lectura ajustada anterior, el tope era `80 % × 108.843,30 = 87.074,64` y la cuota neta `25.279,73`: una desviación de **2.808,86 €** frente al Manual.

## Decisión adoptada

### IP, tributación individual

Se adopta la **base de la cuota íntegra total**. `adjusted_ip_gross_tax` y `adjusted_quotas` conservan la exclusión de la letra b) para `quotas_considered` y `excess_amount`. En cambio:

```text
reducción = min(exceso, 80 % × max(0, cuota íntegra IP))
```

`reduction_share` individual pasa a ser `reducción / max(0, cuota íntegra IP)`, no `reducción / cuota ajustada`. Si no hay bienes improductivos, las dos bases coinciden y ningún resultado cambia.

### IP, tributación conjunta

El art. 31.dos exige acumular las cuotas íntegras y prorratear según ellas. Si `Q_i` es la cuota íntegra de cada miembro, `Q = Σ Q_i`, `E` el exceso familiar y `R` la reducción familiar:

```text
R = min(E, 80 % × Q)
share_i = Q_i / Q
reducción_i = R × share_i
neto_i = Q_i - reducción_i
```

La exclusión agregada de bienes improductivos sigue aplicando únicamente al exceso comparado con el 60 %. Se conservan las interfaces: en IP, `reduction_amount` sigue publicando la reducción familiar `R` y `reduction_share` la participación `share_i` en tributación conjunta.

### Redondeo

El tope, el mínimo y el prorrateo se componen en `decimal`; cada magnitud legal se convierte a `money` una sola vez al publicarla, conforme al ADR 003 §3.c.1 y §3.d. No se encadenan productos o divisiones sobre `money`.

### ITSGF

El art. 3.Doce.1 de la Ley 38/2022 dice literalmente:

> A estos efectos, resultarán aplicables las reglas sobre el límite de la cuota íntegra del Impuesto sobre el Patrimonio, establecidas en la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, si bien, en el supuesto de que la suma de las cuotas de los tres impuestos supere el límite anterior, se reducirá la cuota de este impuesto hasta alcanzar el límite indicado, sin que la reducción pueda exceder del 80 por 100.

Y el apartado dos ordena prorratear «en proporción a sus respectivas cuotas íntegras en este impuesto». La remisión expresa a las reglas del art. 31 LIP lleva a la misma distinción: la exclusión por bienes improductivos se mantiene para comparar con el 60 %, mientras que «la cuota de este impuesto» cuyo 80 % limita la reducción es la cuota íntegra ITSGF. La cláusula «si bien» cambia el impuesto que se reduce, no la base del tope.

En `ItsgfJointLimit` la rama **individual ya aplicaba** el 80 % a `itsgf_gross_tax`; no cambia. La rama **familiar** sí restaba la exclusión antes de calcular el tope. Ahora acumula primero las cuotas íntegras familiares y aplica la exclusión familiar solo en `excess_amount`, que no cambia. La reducción familiar se prorratea después por la cuota íntegra individual sobre la suma familiar, también en `decimal` hasta la conversión final.

## Consecuencias y pruebas asociadas (`tests/golden_aeat/`)

- El ejemplo oficial Toledo produce `quotas_considered = 121.440,30`, `limit_amount = 30.600,00`, `excess_amount = 90.840,30`, `reduction_amount = 89.883,50` y `net_gross_tax = 22.470,87` en los backends Python y C; la comprobación selectiva terminó con `2 passed`. Sus ficheros se extrajeron temporalmente del commit `676ad3600`, se ejecutaron y se borraron sin incorporarlos a este cambio.
- Nuevas fronteras Coder y Oracle con bienes improductivos: exceso de `799,99`, `800,00` y `800,01` frente a un tope íntegro de `800,00`. Dan reducciones de `799,99`, `800,00` y `800,00`, y cuotas netas de `200,01`, `200,00` y `200,00`. Con la base ajustada anterior, las tres reducciones habrían quedado en `560,00`.
- Los casos preexistentes `Test_Reduction_80_Below`, `Test_Reduction_80_At` y `Test_Reduction_80_Above`, sin bienes improductivos, conservan sus valores: la corrección no altera ese supuesto.
- Nuevo caso conjunto IP: cuotas familiares `[1.000; 500]`, exclusión familiar `300`, exceso `1.400`; tope íntegro `1.200`, reducción familiar `1.200`, participación `2/3` y neto individual `200`. La base ajustada anterior daba tope y reducción `960` y neto `360`.
- Nuevo caso individual ITSGF: cuota `1.000`, exclusión `300` y exceso `800`; reducción `800` y neto `200`, que ya era el resultado de la rama individual.
- Nuevo caso familiar ITSGF: cuotas `[50.000; 50.000]`, exclusión familiar `40.000` y exceso `90.000`; tope íntegro familiar `80.000`, reducción individual `40.000` y neto `10.000`. La base ajustada anterior daba reducción individual `24.000` y neto `26.000`.
- Entre los tests Catala preexistentes, en `Test_Nonproductive_IP_Tax_Negative_One_Cent`, `Test_Nonproductive_IP_Tax_Zero`, `Test_Nonproductive_IP_Tax_One_Cent`, los casos familiares ya existentes y los Oracle core no se sustituye ningún valor esperado: el exceso no supera el nuevo tope o no existen exclusiones. En `Test_Nonproductive_IP_Tax_One_Cent` se **añade** la aserción `reduction_share = 0.39999` (`399,99 / 1.000`); la reducción `399,99` y el neto `600,01` no cambian.
- **Única aserción preexistente corregida:** `tests/engine/test_tax_optimizer.py::test_partial_exemption_nonproducing_assets_and_entity_condition`. Con la fórmula anterior, la reducción parcial era `575.229` céntimos y la de referencia `583.229`, por lo que el test exigía `575.229 < 583.229`. El ADR 086 exige ahora la igualdad: el exceso parcial es `719.036` y el de referencia `729.036`; ambos superan el tope íntegro `80 % × 729.036 = 583.228,8`, que se redondea una sola vez a `583.229` céntimos. La nueva aserción comprueba `parcial == 583.229 == referencia`. La exclusión de `10.000` céntimos sigue minorando `quotas_considered`, pero no el tope. No se cambia ninguna otra aserción de este caso.
- No se marca ningún módulo como `validado_aeat` ni se modifica `docs/AUDIT_REGISTRY.json`.
