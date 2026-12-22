# Dos ensayos de generación determinista

22 de diciembre de 2026. Base local `85481dc1`. Recomendación para Quod: usar el extractor por unidades para localizar candidatos y el extractor por contexto para rellenar parámetros de contratos revisados. Mantener el cruce independiente. Una cifra correctamente extraída no garantiza que el contrato tenga entradas suficientes para aplicarla.

## 1. Reconstrucción sin consultar el código anterior

Se eligieron dos contratos pequeños y diferentes a partir del backlog. El generador leyó los fragmentos del Planner, el glosario, los ADR y las fuentes de MANIFEST. Se congelaron [los ocho ficheros](freeze.txt) en `e972d52a` antes de abrir las implementaciones y contrastar las pruebas. La ceguera cubre la implementación y las pruebas previas. La metadata incluye notas y umbrales, así que este ensayo mide traducción de contratos a Catala, no descubrimiento autónomo de la norma.

| Ticket | Código previo | Pruebas previas | Fronteras añadidas |
| --- | --- | ---: | ---: |
| W2-CV-23 | Fertilidad, Comunitat Valenciana | 38 | 11 |
| W4-IVR-07 | Recargo de equivalencia, IVA | 57 | 16 |

Se conservaron los ficheros Oracle sin cambios. Los tests del Coder se ampliaron por concatenación y son idénticos entre referencia y regeneración. Cada resultado de la tabla siguiente se repitió en OCaml, Python y C. El recuento de fallos de Clerk no equivale al número de defectos distintos.

| Variante | Commit | Pasados por motor |
| --- | --- | ---: |
| Original con las fronteras nuevas | 3706404e | 122/122 |
| Primera versión regenerada que compiló | 8dec5104 | 105/122 |
| Tras reparar el suelo de la deducción | a04377d5 | 122/122 |
| Tras conservar marcadores literales y regenerar el índice | c3ea21da | 122/122 |

La primera emisión falló antes de las pruebas por las citas Markdown del IVA. Después faltaba la palabra clave `pattern`. Se corrigieron ambas incidencias siguiendo los diagnósticos. El contraste detectó que un coeficiente negativo podía generar una deducción negativa. En ese punto se consultó la referencia y el ADR 003 §4.1. La versión corregida ya no es ciega. La puerta de literalidad rechazó dos viñetas y se conservaron las citas originales con sangría. Las huellas de las pruebas generadas no cambiaron en ninguna revisión. El resultado final pasa check_repo con 152 avisos. La igualdad observada se limita a estas pruebas.

## 2. Contratos pendientes

| Ticket | Estado inicial | Coder + Oracle por motor | Resultado local |
| --- | --- | ---: | --- |
| W5-IP-20, Patrimonio 36 y 37 | Esqueleto | 7 + 9 | lab2/candidate, 18f06d67 |
| W2-BI-28, Bizkaia 93 bis y 93 ter | Sin fichero | 8 + 12 | lab2/blocked, edf13287 |

Patrimonio pasó al primer cruce y supera check_repo y collect_reports estricto. Bizkaia requirió delimitar los argumentos de Money.min antes del cruce satisfactorio. El Oracle y el Auditor trabajaron separados del Coder. Los cuatro cierres de Bizkaia señalan la misma limitación. El contrato solo recibe importes agregados y edad. No permite distinguir el quinto ejercicio del sexto. La cuantía se ensayó para saldos ya elegibles. La frontera de caducidad queda sin comprobar y las dos puertas estrictas fallan. El Planner debe fijar la responsabilidad del llamador o incorporar el ejercicio de origen antes de levantar el bloqueo.

No se promovió ningún estado a validado por AEAT. No se ejecutaron liquidaciones completas, fuzzing ni Wave Gate. No se tocó main ni se enviaron datos a modelos externos.

## Comparación de métodos

Los tres métodos recibieron los mismos intervalos del Planner. Se puntuaron conjuntos de pares de unidad y valor necesarios en los cálculos, sin contar cifras citadas en referencias externas. Se verificaron también los nombres de los parámetros del extractor contextual. La muestra se usó para diseñar los patrones. Los tiempos de extracción son sumas de medianas de siete series de 200 vueltas sobre texto en memoria.

| Método | Histórico exacto | Pendiente exacto | Aciertos / necesarios | Extras | Tiempo de las cuatro extracciones |
| --- | ---: | ---: | ---: | ---: | ---: |
| Regex anterior | 0/2 | 1/2 | 2/10 | 0 | 227,43 µs |
| Regex por unidades | 1/2 | 2/2 | 10/10 | 1 | 130,86 µs |
| Regex por contexto | 2/2 | 2/2 | 10/10 | 0 | 14,62 µs |

La expresión por unidades reconoce miles, decimales con coma, porcentajes escritos, intervalos de edad y el literal «cinco». También recupera el 21 % del artículo 90 citado junto a la tabla del recargo. La contextual usa los apartados seleccionados y distingue los cuatro tipos sin incorporar ese porcentaje. Es más rápida aquí porque examina menos texto. No existe evidencia para extrapolar el 4/4 al resto del corpus. Los siete pasajes numéricos de la primera tanda siguen pasando con la expresión por unidades.

[Mediciones](methods.json) y [ejecución de motores](engines.json). La generación con lectura, validación de huellas y fronteras en memoria tardó 4,26 ms en la pareja histórica y 3,42 ms en la pendiente, sumando medianas de siete series de dos vueltas. No incluye preparación, auditoría ni compilación. El original tardó 58,89 s en tipado y pruebas, el contraste final 63,97 s. La diferencia no permite afirmar una aceleración de Clerk. Los cruces individuales de los pendientes tardaron 84,59 s y 60,49 s con esperas incluidas. El intento fallido de Bizkaia añadió 55,41 s. El tiempo del primer OCaml histórico fallido no se registró.

## Reproducción

Ejecutar desde la raíz de lab/determinista-2. No es necesario abrir pruebas reservadas. Las salidas se generan en directorios nuevos. [El contrato](../../../scripts/lab_fiscal/round2.json) fija las huellas y las respuestas de referencia. El generador rechaza cambios de fuente, contrato o valores. Las versiones intermedias de formato y sintaxis están registradas en v2.txt a v5.txt.

```sh
out=$(mktemp -d)
python3 scripts/lab_fiscal/round2.py "$out/h" --cohort historical > "$out/h.sha"
python3 scripts/lab_fiscal/round2.py "$out/p" --cohort pending > "$out/p.sha"
cat "$out/h.sha" "$out/p.sha" | diff - docs/lab_fiscal/segunda/final.txt
python3 scripts/lab_fiscal/measure2.py
python3 -m unittest discover -s scripts/lab_fiscal
```

Para el integrador, con los commits locales de las ramas de laboratorio disponibles, las siguientes órdenes reproducen la comparación y los cruces. Para repetir el fallo histórico usar 8dec5104 por separado.

```sh
for rev in 3706404e c3ea21da; do
  dir=$(mktemp -d)
  git worktree add --detach "$dir/run" "$rev"
  (cd "$dir/run" && nix develop --command scripts/clerk_slot.sh bash -ec '
    clerk typecheck
    for b in ocaml python c; do
      clerk test --backend "$b" --color=never src/ccaa/tests/test_valencia_fertility_treatment_deduction{,_oracle}.catala_en.md src/iva/tests/test_iva_retail_surcharge_rate{,_oracle}.catala_en.md
    done')
  git worktree remove "$dir/run"
done
nix develop --command python3 scripts/cross_check_wave2.py W5-IP-20 --base 85481dc1 --coder-branch d5440ede --oracle-branch 3f5bd83d --json
nix develop --command python3 scripts/cross_check_wave2.py W2-BI-28 --base 7d742e85 --coder-branch 11d7f3bc --oracle-branch 95752c39 --json
```

En cada rama de entrega se ejecutan `python3 scripts/collect_reports.py --strict` y `python3 scripts/check_repo.py`. El fallo de lab2/blocked es parte del resultado.
