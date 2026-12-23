# ADR-070: El abatimiento de la DT 9.ª solo reduce ganancias positivas

**Estado:** Aceptado  
**Ámbito:** LIRPF, disposición transitoria novena, regla 1.ª  
**Módulo:** `Capital_gains_exemptions_2025.AbatementCoefficientsDT92025`

## Contexto

La DT 9.ª, regla 1.ª regula la determinación y reducción de ganancias patrimoniales. La regla no establece una minoración aplicable a pérdidas. El módulo recibía `pre_2006_gain` como importe monetario y aplicaba `Money.max of $0` al importe calculado, sin una regla etiquetada que justificase el recorte. ADR 003 §4.1 exige conservar el signo cuando la ley no ordena limitar una magnitud a cero.

El texto aplicable, copiado literalmente de `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md`, disposición transitoria novena, regla 1.ª, es:

> En general, se calcularán, para cada elemento patrimonial, con arreglo a lo establecido en la Sección 4.ª, del Capítulo II, del Título III de esta Ley. De la ganancia patrimonial así calculada se distinguirá la parte de la misma que se haya generado con anterioridad a 20 de enero de 2006, entendiendo como tal la parte de la ganancia patrimonial que proporcionalmente corresponda al número de días transcurridos entre la fecha de adquisición y el 19 de enero de 2006, ambos inclusive, respecto del número total de días que hubiera permanecido en el patrimonio del contribuyente.

> La parte de la ganancia patrimonial generada con anterioridad a 20 de enero de 2006, se reducirá, en su caso, de la siguiente manera:

La ley llama a la magnitud objeto de reducción «ganancia patrimonial» y manda reducir esa parte de la ganancia «en su caso». Una pérdida (`pre_2006_gain <= $0`) no es una ganancia a la que aplicar coeficientes. Tampoco hay reducción si el límite de la letra d) deja sin parte protegida (`protected_transmission_value <= $0`) o el porcentaje aplicable es cero.

## Decisión

`abatement_amount` tiene una regla general etiquetada que calcula el abatimiento sobre la proporción protegida de `pre_2006_gain`, multiplicada por `applied_abatement_percentage`. La secuencia compuesta se calcula íntegramente en `decimal` y se convierte a `money` una sola vez, conforme a ADR 003 §3.d.

Una excepción explícita, con `label` y `exception`, fija el abatimiento en `$0` si `pre_2006_gain <= $0`, `protected_transmission_value <= $0` o `applied_abatement_percentage <= 0%`. Esta excepción representa que no existe una ganancia positiva reducible; no es una limitación general de pérdidas.

`taxable_pre_2006_gain` sigue siendo `pre_2006_gain - abatement_amount`. Por tanto, en caso de pérdida, el abatimiento es `$0` y la salida conserva exactamente el importe y signo negativo recibido. Esto cumple ADR 003 §4.1: el signo se conserva salvo que la ley disponga expresamente un límite.

## Consecuencias y prueba

Se elimina el `Money.max of $0` sin base legal de `abatement_amount`. La prueba `Test_DT9_Negative_Gain_Preserves_Loss_2025` verifica `pre_2006_gain = -$10,000.00`, `abatement_amount = $0` y `taxable_pre_2006_gain = -$10,000.00`.
