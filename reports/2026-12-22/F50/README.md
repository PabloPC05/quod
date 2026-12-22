# F50 · Primera generación de 50 cuantías fiscales de 2026

**45 candidatos técnicos y 5 bloqueos de vigencia.** Los 50 pasaron el contraste matemático de Quod Bench en el primer intento. No hay validación AEAT. Las salidas representan la cuantía imputable al artículo bajo los hechos de entrada, no la liquidación completa ni una decisión jurídica de elegibilidad.

## Selección y congelación

Base local `b59d3332`. Se partió del inventario de preceptos computacionales sin módulo ni ticket y se excluyeron las unidades conocidas de los manifiestos públicos de pilotos locales. Se eligieron intencionalmente reglas porcentuales breves, 49 autonómicas de once territorios y una estatal. No es una muestra aleatoria del corpus. La novedad se refiere a esa base y a las cohortes contrastadas, no a cualquier rama privada.

Se envió el [manifiesto público](public.json) a Quod Bench antes de emitir Catala. Huella SHA-256 `ed604c0816e8592578aac6f03bcd931258d226b454e0bcba46753977e168a605`. El [plan](plan.json) de `b486cb25` fija metadata, tipos, porcentaje en puntos porcentuales, fronteras y clases. El Oracle congeló sus pruebas en `17109316` y `a264c4f4`. Los controles reservados de Bench nunca se incorporan a esta rama.

| Sublote | Alcance | Artículos | Aciertos en reserva |
| --- | --- | ---: | ---: |
| 01–17 | Cuota del artículo | 17 | 1.329/1.329 |
| 18–40 | Bonificación o deducción en cuota | 23 | 1.348/1.348 |
| 41–50 | Reducción de base | 10 | 744/744 |

## Método y resultados

Las expresiones regulares por unidades recuperan el porcentaje del cuerpo fijado. El programa exige concordancia con el Planner y las huellas antes de generar. Se aplicaron plantillas directas en 46 artículos. En 02, 23, 49 y 50 se pidieron [propuestas JSON a Luna](luna.jsonl) sobre el texto público y la interfaz. Antes de emitir se revisaron las cuatro respuestas, se centralizó la comparación de importes en money y se representaron las exclusiones y la dispensa con label y exception. El generador solo admite la huella de las propuestas revisadas. Tiempo de esas consultas 12,127 s, 1.460 tokens de entrada y 166 de salida. Sin precio monetario medido.

Los dos procesos de emisión inicial duraron 0,083 s y 0,061 s de reloj, sin planificación, consultas, auditoría ni compilación. **Cero reparaciones de Catala después del primer intento.** La revisión de vigencia sí cambió la clasificación de F50-30. Las 50 huellas del [informe de desarrollo](https://github.com/PabloPC05/quod-bench/blob/c9d71cb/reports/fifty-development.json) coinciden con la regeneración. Su árbol coincide con el de la [reserva ciega](https://github.com/PabloPC05/quod-bench/blob/c9d71cb/reports/fifty-final.json).

| Comprobación | Resultado |
| --- | ---: |
| Casos propios del Coder | 285 |
| Casos independientes del Oracle de Quod | 681 |
| Total en cada motor, OCaml, Python y C | 966/966 |
| Bench desarrollo | 4.245/4.245 |
| Bench reserva, una ejecución | 3.421/3.421 |
| Bench perturbación de un céntimo detectada | 50/50 módulos |
| Bench omisión de requisitos booleanos detectada | 49/49 aplicables |

La vía de plantillas sumó 3.533 aciertos de desarrollo y la asistida por Luna, 712. Se asignaron artículos diferentes. Estos resultados no permiten atribuir superioridad a una vía. Solo se evaluó un candidato por artículo. [Evidencia por módulo y agregados](evidence.json).

## Puertas y vigencia

Los primeros cruces agrupados fueron `7c6f157e` (46 módulos, 894 pruebas por motor, 163,862 s) y `d311df3a` (4 módulos, 72 pruebas por motor, 63,682 s). Los tiempos suman tipado global y ejecuciones dentro de una plaza, sin cola ni arranque Nix. Pueden solaparse.

La auditoría localizó otra modificación de 2026 en Cataluña 641-17. El Planner corrigió su cierre en `0950e2bf` conservando el plan original. El reparto final aparta cinco artículos. Las cuantías se comprobaron bajo la redacción citada. El día de devengo y el intervalo de efectos siguen sin resolverse en el contrato anual.

- `lab50/release`, base de pruebas `9ceab6ca`. 45 módulos, cuatro cierres por ticket, check_repo en verde con 152 avisos y collect_reports estricto en verde.
- `lab50/quarantine`, `b6e99c9a`. F50-30, 33, 34, 38 y 39. Cataluña 641-17, 642-9 y 642-10 e Illes Balears 14 septies y 19 quinquies. Las puertas siguen en rojo por 19 observaciones sobre esos cinco artículos. No integrar sin acreditar vigencia.

Se asume que el llamador aporta hechos jurídicos ya calificados, bases depuradas y las porciones de cuota correspondientes. Una salida cero fuera del supuesto indica ausencia de cuantía en este artículo. Se excluyen otros tipos alternativos, cuotas fijas y obligaciones de presentación. No se ejecutó el cierre Wave Gate, fuzzing de los nuevos módulos ni liquidaciones oficiales completas. Los estados de cobertura se conservan pendientes.

El [segundo cruce](timings.json) sobre el reparto definitivo pasó 882 casos por motor en los 45 candidatos (141,709 s) y 84 por motor en los cinco condicionados (54,574 s). No se vuelven a contabilizar como pruebas distintas.

## Reproducción local

Desde la rama de entrega, con Python 3.11 o posterior y Nix. La regeneración utiliza el JSON revisado y no invoca proveedores externos. La verificación de Bench lee solo informes públicos del commit local `c9d71cb` y no relanza la reserva.

```sh
out=$(mktemp -d)
python3 scripts/lab_fiscal/fifty.py "$out/candidates"
python3 scripts/lab_fiscal/fifty.py "$out/conditional" --blocked
python3 scripts/lab_fiscal/verify50.py --bench ~/quod-bench > "$out/bench.json"
diff docs/fifty/evidence.json "$out/bench.json"
python3 -m unittest discover -s scripts/lab_fiscal
python3 scripts/check_repo.py
python3 scripts/collect_reports.py --strict
nix develop --command scripts/clerk_slot.sh python3 scripts/lab_fiscal/run50.py "$out/log"
```

Para ejecutar el grupo aislado, repetir las últimas tres órdenes en su worktree con un directorio de salida nuevo. El primer fallo jurídico no debe impedir registrar el resultado técnico de Clerk.
