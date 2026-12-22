# A20 · revisión final de los candidatos

La lista final de Loop tiene SHA256 `24cb54466dd2eceb856089c10f79f2fdd167d398edccf4d970d459a9ba19168b`. Los 17 archivos revisados coinciden con sus huellas, la declaración pública y la transcripción fijada. En 06, 08 y 09 la comparación requiere quitar la sangría Markdown ante las notas. No vi dobles redondeos, exclusiones artificiales de conflictos ni conexiones a otros módulos. La revisión es estática y no concede validación fiscal. Sin acceso a reservas ni registros de generación.

**Alcance.** Hay 17 implementaciones evaluables. Ninguna acredita toda la cadena desde hechos originales bajo el criterio estricto de R20. La ausencia de productor es una limitación de integración. No implica por sí sola que la aritmética del artículo aislado sea incorrecta. Las seis escalas reproducen sus filas y los cuatro casos de igualdad señalados producen el mismo importe en ambos tramos. No se debe generalizar esa igualdad a otras escalas.

| ID | Hallazgo en el candidato | Límite para la cobertura integral |
|---|---|---|
| 01 | Las 11 filas de tarifa coinciden. En igualdad usa la anterior. | Base liquidable recibida sin productor. |
| 02 | Ocho filas. Respeta la nueva fila, incluido el salto de un céntimo en 5.347.998,03. | Base liquidable recibida sin productor. |
| 03 | Cinco filas. En igualdad usa la anterior. | Base recibida y elección de tarifa general frente a 633-2 externa. |
| 04 | Sin candidato final. | Excluido por Loop tras pruebas públicas. |
| 05 | Clasifica cuatro grupos, grados, edad y tope. | No acredita equiparación del art. 60.1 para parejas estables. |
| 06 | Ocho filas. En igualdad usa la anterior. | Base liquidable recibida sin productor. |
| 07 | Dieciséis filas y cambio en igualdad conformes. | Modalidad delimitada por contrato y base liquidable recibida. |
| 08 | Ocho filas vigentes según la fuente. En igualdad usa la anterior. | Base liquidable recibida sin productor. |
| 09 | Distingue adquisición, clases y ambos umbrales. Suma el parentesco. | Grado oficial y reducción por parentesco se reciben externamente. |
| 10 | Aplica grado y adquisición. El tipo de discapacidad no diferencia importes en el artículo. | Parentesco externo. La mejora presupone que nadie agregó previamente la reducción estatal sustituida. |
| 11 | Comprueba primero el grado superior y preserva la compatibilidad. | Grado reconocido externamente y falta enlace al parentesco. |
| 12 | Sin candidato final. | Excluido por Loop tras pruebas públicas. |
| 13 | Cuatro intervalos y coeficientes de los grupos reproducidos. | Falta derivar parentesco del art. 631-2, patrimonio y cuota. |
| 14 | Multiplica la base por el tipo indicado. | No resuelve requisitos del 31.2 ni selección del tipo en 34 y siguientes. |
| 15 | Ajusta la base antes de aplicar el tipo. | No acredita base del grupo, tipo del 69 ni procedencia y límites de los ajustes del 105. |
| 16 | Aplica primero bonificaciones estatales y después autonómicas. | Recibe las dos cuantías efectivas. No determina el derecho ni la cuantía de cada fase. |
| 17 | Aplica primero deducciones estatales y después autonómicas. | Sin conexión a 35 ni determinación de deducciones. |
| 18 | Distingue primera copia, documento, objeto, registro y exclusiones. Agrega cuota fija. | Base, sujeción a otros tributos y cuota fija precalculadas. No discrimina tipos especiales. |
| 19 | Sin candidato ni prueba Oracle ejecutable. | Remisión al apartado 67.3 sin contenido. Mantener cuarentena. |
| 20 | Aplica grupo I por muerte, con intervalos y tipos literales. En los demás casos usa el coeficiente suministrado. | Falta art. 22 estatal, incluida la corrección por salto entre tramos. |

Los intervalos de fuente y las remisiones se detallan en [contracts.md](contracts.md). Las medidas estáticas por módulo se conservan en [modules.json](modules.json). Las pruebas independientes se congelaron antes de leer candidatos, en la rama lab20/a20-oracle, commit 5d8dfb9a. El cruce en motores corresponde a Loop.

```sh
python3 docs/a20-audit/verify.py
python3 docs/a20-audit/inspect_modules.py "$ROOT/src/a20/2026" | diff - docs/a20-audit/modules.json
```
