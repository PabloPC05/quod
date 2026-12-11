> Module Cantabria_depopulation_residence_deduction
> Using Fiscal_types

# W2-CB-15 — Deducción por residencia habitual en un municipio afectado por riesgo de despoblamiento (art. 2.11.5)

La deducción del art. 2.11.5 es un porcentaje de la cuota íntegra autonómica con dos condiciones
subjetivas y un tope por contribuyente. El contribuyente menor de cuarenta años en la fecha de
devengo que acredite residencia habitual durante todo el año natural en un municipio afectado por
riesgo de despoblamiento deduce el 20 % de esa cuota, limitado a 500 euros; en declaración conjunta
la cuantía es «aplicable por cada uno de los contribuyentes que cumpla los requisitos establecidos».
La aplicación del importe a la cuota líquida autonómica y su suma con el resto de deducciones son
del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (norma
`CCAA_CANTABRIA` del `sources/MANIFEST.json`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), líneas 292 a 297. Se omiten las notas `<small>` de
consolidación (historial de reformas), que no forman parte del texto articulado
(`sources/README.md`). El Manual práctico de Renta 2025 reproduce el mismo epígrafe —«El 20 por 100
de la cuota íntegra autonómica. El límite máximo de la deducción será de 500 euros»— y concreta que
la edad exigida se mide «a la fecha de devengo del impuesto», sin separarse del texto articulado.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **La edad se computa en años cumplidos a la fecha de devengo.** «Menor de 40 años» es `< 40` en la
   edad cumplida (ADR 002 y ADR 003 §1.1): quien cumple cuarenta años el mismo día del devengo ya no
   deduce, y quien los cumple al día siguiente sí. El cómputo civil lo resuelve
   `Fiscal_types.CompletedAge`, que recorta el aniversario al último día del mes cuando el 29 de
   febrero no existe en el año de referencia (ADR 003 §2.2), y la fecha de referencia es la de
   devengo del art. 61.3.ª LIRPF, que el llamador entrega.
2. **La residencia durante todo el año natural entra ya acreditada.** Que el municipio esté
   delimitado como afectado por riesgo de despoblamiento (Orden PRE/1/2025) y que la residencia se
   mantenga los 365 días del año son hechos que el llamador resuelve contra el padrón y la
   delimitación vigente (ADR 003 §4.2); el `scope` recibe un único booleano con la respuesta.
3. **El 20 % y el tope de 500 euros son una sola cadena en `decimal` (ADR 003 §3.d.1).** El producto
   `cuota × 20 %` se compone en `decimal`, se acota al tope legal en esa misma escala y se convierte a
   `money` una única vez. Hacer el producto sobre `money` redondearía a céntimos antes de comparar
   con el tope y desplazaría el umbral justo en el céntimo que separa 499,99 de 500,00 (ADR 003 §3.a).
4. **El tope de 500 euros es por contribuyente, no por declaración.** El párrafo segundo repite la
   cuantía «por cada uno de los contribuyentes que cumpla los requisitos», de modo que el importe
   unitario ya topado se multiplica por el número de contribuyentes con derecho. Ese producto es por
   un entero y no vuelve a redondear (`rounding_notes` del backlog).
5. **El suelo en `$0` cubre la cuota negativa y el contador imposible (ADR 003 §4.1 y §4.4).** Una
   cuota íntegra autonómica negativa es un dato fuera de dominio del llamador: el importe unitario
   baja hasta 0,00 antes de multiplicarse, y un número negativo de contribuyentes se acota con
   `Integer.max of (…, 0)`, así que la deducción nunca resulta negativa.
6. **Sin los dos requisitos no hay deducción.** Es un derecho condicionado, no un importe que se
   module: se declara un `label` con el importe nulo y se encadena la excepción al `label` del
   cálculo, sin `not` sobre la condición (`AGENTS.md` §1.2).

## Texto literal

### Artículo 2. Deducciones sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas. Apartado 11.5.

11.5 Por residencia habitual en un municipio afectado por riesgo de despoblamiento.

El contribuyente menor de 40 años con residencia habitual durante todo el año natural en un municipio afectado por riesgo de despoblamiento podrá deducirse de la cuota íntegra autonómica el 20 % de su importe hasta un límite de 500 euros.

En el supuesto de tributación conjunta, la cuantía de la deducción será aplicable por cada uno de los contribuyentes que cumpla los requisitos establecidos.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cantabria.json`, ticket
`W2-CB-15`, huella `e4a392be33fe8933df22dfe3981b527718dc6f8a2ee64a5161e18a349e6b2c1b`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CantabriaDepopulationResidenceDeduction:
  # Art. 2.11.5: «El contribuyente menor de 40 años con residencia habitual durante todo el año
  # natural en un municipio afectado por riesgo de despoblamiento podrá deducirse de la cuota
  # íntegra autonómica el 20 % de su importe hasta un límite de 500 euros».
  input regional_gross_tax content money
  input taxpayer_birth_date content date
  # Art. 2.11.5 y Manual 2025: «menor de 40 años a la fecha de devengo del impuesto».
  input accrual_date content date
  input resided_whole_year_in_depopulation_municipality content boolean
  # Art. 2.11.5, párrafo segundo: «En el supuesto de tributación conjunta, la cuantía de la
  # deducción será aplicable por cada uno de los contribuyentes que cumpla los requisitos».
  input qualifying_contributors content integer
  internal taxpayer_age content integer
  internal requirements_met content boolean
  internal deduction_per_contributor content money
  output depopulation_residence_deduction content money
```

## Implementación

```catala
scope CantabriaDepopulationResidenceDeduction:
  # Art. 2.11.5 y art. 61.3.ª LIRPF: edad cumplida a la fecha de devengo, con
  # `Fiscal_types.CompletedAge`, que recorta el aniversario al último día del mes cuando el 29 de
  # febrero no existe en el año de referencia (ADR 001 y ADR 003 §1.3 y §2.2).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 2.11.5, párrafo primero: «El contribuyente menor de 40 años con residencia habitual
  # durante todo el año natural en un municipio afectado por riesgo de despoblamiento». «Menor de
  # 40 años» es `< 40` en años cumplidos (ADR 002 y ADR 003 §1.1): cuarenta años exactos en la
  # fecha de devengo no dan derecho. La residencia durante todo el año natural y la delimitación
  # del municipio entran ya resueltas por el llamador en un único booleano (ADR 003 §4.2), y las
  # dos condiciones se acumulan: la segunda no sustituye a la edad.
  definition requirements_met equals
    taxpayer_age < 40
    and resided_whole_year_in_depopulation_municipality

  # Art. 2.11.5: «el 20 % de su importe hasta un límite de 500 euros». El producto se compone en
  # `decimal` para que el redondeo a céntimos de `money` no desplace el tope (ADR 003 §3.a), el
  # tope legal se aplica en esa misma escala y la conversión a `money` es la única de la cadena
  # (ADR 003 §3.d.1). El suelo en `$0` deja en 0,00 una cuota íntegra autonómica negativa, que es
  # un dato fuera de dominio del llamador (ADR 003 §4.1 y §4.4).
  definition deduction_per_contributor equals
    $1.00 * (Decimal.max of 0.0,
      (if (decimal of regional_gross_tax) * 20% > 500.00
       then 500.00
       else (decimal of regional_gross_tax) * 20%))

  # Art. 2.11.5: sin edad menor de cuarenta años a la fecha de devengo o sin residencia habitual
  # durante todo el año natural en un municipio afectado por riesgo de despoblamiento no hay
  # derecho a la deducción.
  label no_right_to_depopulation_residence_deduction_art_2_11_5
  definition depopulation_residence_deduction equals $0

  # Art. 2.11.5, párrafo segundo: «En el supuesto de tributación conjunta, la cuantía de la
  # deducción será aplicable por cada uno de los contribuyentes que cumpla los requisitos
  # establecidos». El importe unitario ya topado en 500 euros se repite por contribuyente con
  # derecho; el producto es por un entero y no vuelve a redondear. Un contador negativo es un dato
  # fuera de dominio y se acota con `Integer.max of (…, 0)` (ADR 003 §4.1 y §4.4).
  label depopulation_residence_deduction_art_2_11_5
  exception no_right_to_depopulation_residence_deduction_art_2_11_5
  definition depopulation_residence_deduction
  under condition requirements_met
  consequence equals
    deduction_per_contributor
    * (decimal of Integer.max of (qualifying_contributors, 0))
```
