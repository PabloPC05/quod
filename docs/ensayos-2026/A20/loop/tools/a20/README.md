# A20 · ensayo aislado de 2026

El lote está fijado en `fixture/public.json` y la selección se comprueba contra las 453 exclusiones y la base de Quod. El directorio destino debe ser nuevo. El comando usa la suscripción de Codex y requiere autorización para otra ejecución, además de Nix, Node, Python, SQLite y los checkouts locales de preparación, Oracle y Bench de Pablo.

```sh
bash tools/a20/bootstrap.sh "$HOME/tmp/nuevo-a20" "$HOME/q20-handoff"
```

Crea una sola cola. Comprueba las fuentes, congela las pruebas públicas, solicita un redactor por unidad mediante el transporte aislado de Loop, repite el diagnóstico público antes de permitir un segundo turno y comprueba el reinicio. Prueba los candidatos con Bench de desarrollo, Quod y los tres motores. El código 4 al finalizar indica que la auditoría externa sigue pendiente. No promueve referencias ni consume la reserva. El ejecutor del ensayo usa su propia tabla SQLite y no ensaya la integración CAS del daemon de producción.

La selección, los contratos y los casos públicos de este ensayo se diseñaron expresamente para A20. El comando reproduce esa planificación congelada. No infiere contratos nuevos. Los productores externos pendientes figuran en la auditoría por artículo. No atribuir crédito jurídico a una comparación matemática.

Para comprobar el lote histórico sin contactar con modelos ni ejecutar casos reservados, desde su directorio:

```sh
python3 -B loop/tools/a20/close.py
```

Este verificador específico comprueba las evidencias del lote, incluida la denegación del cierre estricto. Un resultado satisfactorio del verificador solo confirma la consistencia del informe. Los cambios de formato y clasificación posteriores a la medición se prueban desde este directorio con `python3 -B -m unittest test_a20`.
