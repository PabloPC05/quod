# A20-20261222-01 · cierre sin promoción

**No activar la formalización sin supervisión.** Los 17 candidatos contrastables tienen dependencias o hechos sin acreditar. El control estricto rechazó los 17 tras incorporar los informes del auditor. Los otros tres artículos quedaron bloqueados. Ningún artículo obtuvo crédito integral, validación AEAT ni integración.

| Medida | Resultado sobre 20 |
|---|---:|
| Primer turno con pruebas públicas superadas | 13 (65 %) |
| Tras segundo turno en el mismo hilo | 14 (70 %) |
| Tras subsanar el marcado editorial fuera de la medición | 17 (85 %) |
| Artículos íntegros con procedencia acreditada | 0 |

## Ejecución y límites

Base Quod `b59d3332925bc34c2283463f094afcccfe4163bd`. Selección fija de 20 artículos autonómicos y estatales de 2026, con fuentes completas y 453 exclusiones verificadas. Se comprobaron también los identificadores de pilotos locales. Contratos y pruebas públicas preparados para este lote con asistencia del orquestador. Se congelaron antes de candidatos. El método no acredita planificación desatendida desde cero. El ensayo usa el transporte aislado de Loop, una cola SQLite específica y worktrees separados. No ejercitó una promoción real a la rama fiscal.

19 sesiones independientes de Luna, 25 turnos. El segundo turno resolvió A20-05. Las notas editoriales al comienzo de línea en 04, 06, 08 y 09 causaron errores de Catala en el esqueleto. En 09 el segundo turno repitió la declaración. El verificador rechazó el formato como infraestructura y se reanudó manualmente desde 10. Tras cerrar la cola se sangraron solo las notas sobre el primer candidato de cada uno de esos cuatro artículos. 06, 08 y 09 se recuperaron sin cambiar expresiones ni resultados esperados. La medición conserva los fallos originales. No se repitió ninguna sesión. El reinicio final mantuvo exactamente el volcado SQLite.

04 usó el tramo previo en el umbral de 39.155,94 EUR. 12 extendió una reducción mortis causa a adquisiciones entre vivos. Ambos fallaron en los tres motores y se excluyeron. 19 se puso en cuarentena antes de redactar por remisión al artículo 67.3 sin contenido. El auditor detectó también selección de la fila anterior en igualdad en 01, 03, 06 y 08, sin diferencia monetaria observada en esos cortes.

## Evidencias

- 443 pruebas públicas y 472 independientes superadas en cada uno de OCaml, Python y C para los 17 candidatos. El Oracle se preparó a ciegas y terminó de congelarse durante la redacción, antes de que su autor revisase los candidatos. El panel de Bench se congeló antes de redactar.
- Desarrollo con 6.114 de 6.114 casos ejecutados y 8.885 campos exactos sobre 7.225 casos planificados. Reserva consumida una sola vez por Bench con 5.616 de 5.616 ejecutados, 8.366 campos exactos y 6.484 importes sin error. Quedaron 1.001 casos de reserva sin ejecutar de 6.617. No se exponen casos reservados.
- Comprobaciones de texto, fronteras, contratos, repositorio, tipado global y pruebas satisfactorias. El control de informes pasó inicialmente sin los cierres de A20. Tras incorporarlos registró 17 dudas de gravedad alta y denegó el cierre. Los 152 avisos del repositorio se conservan en el registro.
- Duración hasta el contraste final y el cierre estricto de 732 segundos. La suma de tiempos de sesión y verificación individual fue de 266,039 segundos. Consumo comunicado por Luna de 34.409 tokens de entrada y 6.729 de salida. Sin tarifa verificable por turno, el coste monetario queda desconocido. No incluye tokens del orquestador ni de los auditores.
- [Detalle por artículo](coverage.csv), [revisión independiente](logs/results.md), [dependencias](logs/contracts.md), [selección](public.json), [huellas finales](final.hashes), [resumen](summary.json) y [comprobación local](loop/tools/a20/README.md).

Los cambios posteriores que evitan interpretar las notas como directivas y aíslan errores de formato se comprobaron con pruebas locales. No se aplican retroactivamente al resultado. Antes de repetir conviene exigir procedencia de las entradas, modelar las remisiones y verificar el esqueleto antes de gastar turnos de Luna.
