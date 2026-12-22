# Revisiones independientes del piloto fiscal

Cada revisión se hizo con una sesión nueva de Claude Code en modo seguro, sin persistencia, con Read, Glob y Grep. Las copias carecían de historial Git e informes. Los JSON identifican las sesiones y el modelo. Los informes Markdown conservan el veredicto de cada sesión.

| Ronda | quod-loop | Herramientas Quod | Datos del piloto |
| --- | --- | --- | --- |
| [1](r1.md) | dc3f6b5 | e968414 | 8a04894 |
| [2](r2.md) | d754cf4 | e968414 | 8a04894 |
| [3](r3.md) | f0d8019 | 7a85b21 | 8a04894 |
| [4](r4.md) | c6023de | f34f8d7 | 8a04894 |
| [5](r5.md) | 0ca5f49 | 99b1abb | 61a09f7 |

La quinta revisión es estática y aprueba el piloto autónomo T1/T2 de alcance congelado. Las ramas de pruebas y herramientas están separadas. Los casos nuevos no modifican las evidencias del piloto original.

- [Suite del orquestador](six.log) y [suite de scripts de Quod](q6.log).
- [Pruebas de mutación](mut.log) sobre una copia aislada de los ocho módulos.
- [Reinicio con las herramientas fijadas](pinned.jsonl) y [rechazo con otras herramientas](changed.jsonl).
- [Puertas del candidato real LIRPF 40 con las herramientas nuevas](gate-final.json).
