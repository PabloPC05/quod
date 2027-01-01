# Ruta vertical de carga total — caso Pazos

Primera ruta vertical **operativa** de `engine/`: un socio residente en Galicia y una sociedad no
cotizada en territorio común, con una transmisión de participaciones no cotizadas y una retribución
de trabajo ya prestado. No es un informe fiscal ni asesoramiento: es la orquestación que publica
**qué está calculado, con qué evidencia y qué falta**.

## 1. Qué hace y qué no hace

| Hace | No hace |
| :--- | :--- |
| Ejecuta la cadena real de Catala del IRPF estatal y gallego (`clerk build` → `_target/python`) | No reimplementa ninguna regla de impuesto en Python |
| Publica términos por actor, ejercicio e impuesto, con estado y evidencia | No inventa un tipo fijo para el Impuesto sobre Sociedades ni para el ISD |
| Calcula el delta marginal con **dos ejecuciones** de la misma cadena | No estima ahorros ni recomienda una opción |
| Separa caja (retención, IVA recuperable) de carga | No suma una retención a la cuota ni cuenta el IVA deducible como coste |
| Rechaza ordenar un total con algún término sin cifra | No presenta un total incompleto como «el menor» |
| Publica la matriz de huecos concretos con su ticket | No declara `validado_aeat` ningún término: su cadena tiene módulos `auditado` |
| Calcula la retención de la actividad profesional con W1-18 y W4-PF-03 | No escribe ningún porcentaje: ni el 15 % ni el 7 % de inicio |
| Distingue el hecho que no existe (`not_applicable`) del que no consta (`unavailable`) | No rellena con cero ni un impuesto ausente ni uno desconocido |
| Publica los bloqueos de la puerta de carga total, término a término | No emite una `Recommendation`: faltan dos escenarios reales y evidencia oficial |

## 2. Piezas

```
engine/vertical_states.py       estados, términos, flujos, evidencia
engine/vertical_coverage.py     estado de cada módulo, LEÍDO de docs/COVERAGE.md
engine/vertical_catala.py       puente opcional al backend Python de `clerk build`
engine/bridge.py                puente `ctypes` al backend C (`_target/c`), con `evaluate()`
engine/vertical_irpf.py         cadena IRPF estatal + Galicia, de las rentas al Modelo 100
engine/vertical_facts.py        hechos del caso (perfil sintético) y validación de esenciales
engine/vertical_scenarios.py    catálogo S1…S7, admisibilidad y huella económica
engine/vertical_delta.py        Δcuota por Δrenta, por actor y ejercicio
engine/vertical_ports.py        puertos de IS (W4-IS-07) e ISD (W5-ISD-04) + sus contratos,
                                con las dos implementaciones que ejecutan Catala
engine/vertical_pazos.py        regularización, RETA societario y controles mercantiles de S7
engine/vertical_joint_smoke.py  smoke conjunto de dos alternativas sintéticas (IS + donación gallega)
engine/vertical_gaps.py         matriz de huecos (genera GAP_MATRIX.md)
engine/vertical_report.py       informe, comparaciones, orden y validador de publicación
engine/trust_budget.py          presupuesto de supuestos `trusted` (compartido con total_burden.py)
engine/vertical_total_burden.py adaptador al contrato de carga total (sin rebajar la puerta)
engine/vertical_cli.py          CLI: run, summary, gaps, docs, contracts, gate, schema
engine/schema/vertical_route_report.schema.json
tests/engine/                   pruebas de integración (sintéticas, no decisionales)
```

## 3. Cómo se ejecuta

```bash
# Una vez: backend Python del modelo (no lo genera la ruta)
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk build
# Opcional: backend C del puente (mismo modelo, sin intérprete)
make -C _target/c libcatala.so lirpf_2026.so ccaa_2026.so

python3 engine/vertical_cli.py summary          # resumen por actor y ejercicio
python3 engine/vertical_cli.py run              # informe JSON (esquema vertical_route_report)
python3 engine/vertical_cli.py gate             # qué impide publicarlo como carga total
python3 engine/vertical_cli.py gaps --markdown   # matriz de huecos
python3 engine/vertical_cli.py docs --write      # regenera GAP_MATRIX y los contratos
python3 engine/vertical_joint_smoke.py run       # smoke conjunto de las dos alternativas (JSON)
python3 engine/vertical_joint_smoke.py summary   # el mismo smoke en Markdown
python3 engine/vertical_joint_smoke.py doc --write  # regenera docs/vertical/JOINT_SMOKE.md

LD_LIBRARY_PATH= nix develop --command python3 -m pytest tests/engine -q
```

Sin `_target/python` el informe se construye igual, con los términos del IRPF `unavailable` y el
comando que falta: el puente no fabrica cifras.

## 4. Estados y evidencia

| Estado | Significado | ¿Suma? |
| :--- | :--- | :--- |
| `determined` | Calculado por un *scope* ejecutado, o dato exacto del caso. Lleva evidencia. | Sí |
| `conditional` | Solo existe si se cumple una condición declarada (una opción, una prueba). | Sí, condicionado |
| `unavailable` | **No hay importe.** Falta módulo, contrato o hecho esencial; lleva motivo y ticket. | Nunca |
| `not_applicable` | El impuesto no existe en el perímetro de estos hechos; lleva el hecho que lo excluye. No es un cero. | Nunca |

Un `determined` con importe `0` es un cero **acreditado** (una liquidación sin cuota, con su
evidencia). Un `not_applicable` no lleva cifra porque no hay hecho imponible. Un `unavailable` es
«no consta»: ni cero ni aplicación. El validador rechaza el importe en los dos últimos.

La evidencia de un término `catala` no es una etiqueta: lleva módulo, *scope*, salida, estado de
`docs/COVERAGE.md` **leído en el momento**, backend, `sha256` del `.catala_en.md` y *commit*.

## 5. Qué se ejecuta de verdad

El caso sintético (`socio_a` / `sociedad_x`, ejercicio 2026) ejecuta, entre otros:
`Exemptions_and_accrual.TemporalImputation`, `Employment_gross.GrossEmploymentIncome`,
`Employment_net.*`, `Movable_capital_income.*`, `Capital_gains_rules.CapitalGainOrLoss` (con el
mínimo del art. 37.1.b), `Tax_bases_integration.*`, `Tax_base_reductions.TaxableBases`,
`Minimo_personal.*`, `Galicia_scale.*` vía `Galicia_tax_liability.GaliciaTaxLiability`,
`State_gross_tax.StateGrossTax`, `State_deductions.StateNetTaxLiability` y
`Filing_obligation_and_modelo100.Modelo100StateReturn`.

Tres consecuencias del caso, todas del módulo y no de este código:

- El precio pactado (40.000,00) queda por debajo del mínimo del art. 37.1.b) (60.000,00): la ganancia
  es 49.800,00 y no 29.800,00. Con prueba del precio entre partes independientes, 29.800,00.
- La retribución se imputa al ejercicio de **exigibilidad** (art. 14.1): si se exigiera en 2025, la
  cuota de 2026 no la incluye y el ejercicio 2025 se publica como hueco.
- El aplazamiento del precio supera un año (art. 14.2.d) y los hechos **no** declaran si el
  contribuyente ejerce la opción; además el módulo publica la condición y la fecha, no la renta por
  período: la cuota de 2027 se queda sin cifra (G-04). Si la descartara, no habría cuota que publicar
  en 2027 y la imputación de 2026 no cambiaría.

### Entradas opcionales de Pazos en 2026

`vertical_report.build(case)` activa los puertos con los siguientes campos de `Case`. El perfil
sintético por defecto conserva las ausencias. Los ejemplos reproducibles están en
[`test_vertical_pazos_catala.py`](../../tests/engine/test_vertical_pazos_catala.py).

| Campo | Qué aporta el llamador | Qué publica la ruta |
| :--- | :--- | :--- |
| `company_tax_facts` | `CompanyTaxFacts` del período y sociedad del caso | Cuota líquida ordinaria de IS si se acredita el supuesto sin ajustes de cuota ni tributación mínima. Queda abierta la diferencial. |
| `gift_tax_facts` | `GiftTaxFacts` de la donación separable de S5 con el socio como donatario | Cuota tributaria de la liquidación ordinaria gallega. No se ejecuta ante encubrimiento. |
| `regularisation` | `RegularisationFacts` y el indicador de trabajo encubierto | `S6.accessories` contiene el recargo tras la posible reducción y el interés hasta la presentación. La deuda principal se aporta como hecho. |
| `corporate_reta` | `CorporateRetaFacts` y retribución de administrador exigible en el ejercicio, sin cotización ya incluida | `cotizaciones_ss` recoge el incremento anual de las cuotas mensuales por añadir la retribución a la renta de partida. |
| `corporate_action` | Una operación de S7 con sus datos societarios | `S7.corporate_decision` recoge los controles de Catala. La huella solo incorpora caja cuando el reparto o la adquisición son admisibles y se conoce el importe. |

S6 cubre la autoliquidación extemporánea ordinaria sin requerimiento previo ni dispensa.
El llamador declara los meses completos y, si hay devengo, el tipo aplicable uniforme.
El recargo lo calcula W6-LGT-02 y el interés W6-LGT-01. W6-LGT-07 trata la interrupción de
la prescripción. Quedan fuera las sanciones, la vía ejecutiva y los cambios de tipo.

RETA cubre alta ordinaria durante todo 2026 con base mínima en ambos cálculos. El llamador
declara la base mínima del grupo 7 y los rendimientos previos, excluida la retribución que
se añade. Se reutilizan las tablas y tipos de la Orden PJC/297/2026 de `vertical_autonomos`.

S7 admite dividendos ordinarios y a cuenta de SL y la adquisición de participaciones propias
por un precio declarado. En reducciones, W4-LSC-02 y W4-LSC-08 solo comprueban reserva
y obligación de reducir capital. La restitución y la caja quedan sin determinar.
El JSON de la versión 1 muestra las salidas y la cobertura en `scenarios[].conditions`.
Los accesorios de S6 y los controles mercantiles de S7 quedan fuera de la suma de impuestos.

## 6. Orden: cuándo no se ordena

`Ordering.allowed` es `False` en cuanto un término del perímetro no está `determined` o una
comparación queda abierta. El caso sintético deja abiertos el IS y el coste de caja. Por
eso el informe publica la comparación **desglosada** con sus motivos, que es lo que el caso permite:

El primer par que se publica es el del caso: **venta directa** (`S1`) frente a **retribución real
del trabajo + transmisión** (`S1+S2`). La equivalencia no la declara la ruta: la decide la huella
económica de los hechos (caja por actor y ejercicio, participaciones al final y canal). Con estos
hechos no son equivalentes y se publica el Δ de cuota sin ordenar.

- `S1` frente a `S1+S2`: resultado económico distinto (más caja y otras participaciones). Se
  publica el Δ de cuota, no un orden.
- `S1` frente a `S3`: mismo resultado, distinto reparto temporal, sin coste de caja declarado (G-09).
- `S2` frente a `S4`: misma retribución, distinta exigibilidad; el ejercicio cambia (G-04).

## 6 bis. Presupuesto de supuestos (`trust_budget`)

Cada informe publica qué supuestos **no validados al céntimo contra la AEAT** han tocado sus cifras,
en el informe entero (`trust_budget`) y en cada par actor-ejercicio (`totals[].trust_budget`). Es la
frontera `trusted` de la revisión humana: lo que el revisor tiene que dar por bueno, enumerado.

| Categoría | Cuándo aparece | ¿Bloquea `validado_aeat`? |
| :--- | :--- | :--- |
| `unvalidated_aeat` | Evidencia `catala` de un módulo que `docs/COVERAGE.md` no tiene en `validado_aeat` (o no declara), o importe sin *scope* ejecutado. | Sí |
| `parametric_estimate` | Término `parametrico` del contrato de carga total (tipo efectivo, cuota fija…). | Sí |
| `out_of_scope` | Término `unavailable` (ruta vertical) o `fuera_de_alcance` (carga total): la cifra falta. | Sí |
| `conditional_fact` | Término `conditional` (depende de una condición no acreditada). La ausencia afirmada de un `not_applicable` se anota igual, pero no bloquea. | Sí / No |
| `synthetic_golden_only` | Módulo `validado_aeat` sin ningún caso de contraste oficial identificable, o solo sintéticos. | Sí |

`fully_validated_aeat` **se deriva** (`terms_examined > 0` y cero supuestos bloqueantes); no se asigna.
Cuando la evidencia y la matriz discrepan, manda el estado más débil. Un informe con un solo término
`unavailable`, `conditional`, `parametrico`, `fuera_de_alcance` o de un módulo que no sea
`validado_aeat` no puede salir con `fully_validated_aeat: true`: lo impiden la derivación, el esquema
JSON (`if`/`then`), `vertical_report.validate` y `payload_trust_errors` (para un JSON ya publicado).
`python3 engine/total_burden.py <informe.json>` hace la misma comprobación contra la matriz real. El
presupuesto **no sube ningún estado ni relaja la puerta** de ADR 010 §6: solo hace visible lo que ya
bloqueaba. Hoy ninguna ejecución puede estar validada (ninguna cadena está completa en `validado_aeat`).

## 7. Huecos

La matriz completa, con estado de la fuente y desbloqueo, está en
[`GAP_MATRIX.md`](GAP_MATRIX.md). Los contratos originales de IS e ISD se conservan en
[`IS07_PORT_CONTRACT.md`](IS07_PORT_CONTRACT.md) y [`ISD_PORT_CONTRACT.md`](ISD_PORT_CONTRACT.md).
El registro del smoke sintético de Catala, con el SHA de cada dependencia ejecutada, en
[`SMOKE_CATALA.md`](SMOKE_CATALA.md), y el del smoke conjunto de las dos alternativas —con la base y
las cuotas íntegra y líquida ordinaria del IS y la donación gallega liquidada— en
[`JOINT_SMOKE.md`](JOINT_SMOKE.md).

## 8. Canal factura y renta de actividad

El caso sintético es un contrato laboral; `facts.invoice_case()` es el mismo perfil por **canal
factura**. Ahí la renta es de actividad profesional (arts. 27-32 LIRPF) y la ruta no la aproxima:

- el **neto** de la actividad viaja como hecho (`business_income_cents`); si no consta, la cuota del
  IRPF se publica `unavailable` con el motivo, nunca a cero y nunca reutilizando el bruto como renta
  del trabajo;
- la **retención** del art. 95.1 RIRPF la calcula la cadena auditada: `Withholdings.FixedWithholdings`
  (W1-18) entrega el tipo y `Pf_professional_activity_withholding` (W4-PF-03) resuelve el tramo de
  inicio del 7 % y aplica un solo redondeo. Los hechos del artículo (tramo, comunicación al pagador,
  párrafo cuarto) se declaran; ninguno se presume;
- la retención y la cotización acreditada salen como **flujos** (`retencion`, `cotizacion_ss`), no
  como carga, y la cuota diferencial solo se cierra si la retención está calculada.

## 9. Límites

- **Ningún término está validado**: ninguna cadena de la ruta está completa en `validado_aeat`;
  los módulos legales figuran con su estado de `docs/COVERAGE.md`. Los adaptadores de cuota de IS y
  liquidación gallega están en `auditado`.
  El adaptador de carga total rechaza su publicación como `catala` (ADR 010 §6).
- **Sin `Recommendation`**: la conversión al contrato de carga total está retirada. Publicar una
  propuesta exige dos escenarios completos y reales —no dos copias del mismo informe— y evidencia
  oficial identificable en cada término; hoy no se cumple ninguna de las dos cosas.
- **Sin cifras reales**: el perfil es sintético, los nombres genéricos y ninguna cifra es un dato de
  cliente ni un ahorro recomendado.
- **Sin calificación jurídica**: el motor recibe hechos ya calificados. Un escenario que exige
  calificar el mismo hecho de otra forma no existe en el catálogo, ni siquiera como «no recomendado».
- **Pruebas no decisionales**: `tests/engine/` usa la marca `synthetic_non_decisional`. El contraste
  contra el golden gallego del Manual de Renta 2025 (8.670,45 = 4.405,50 + 4.264,95) comprueba el
  cableado, no acredita exactitud fiscal.
