# quod-loop

Orquestador de formalización continua de legislación española en Catala sobre [quod](https://github.com/PabloPC05/quod).

**Estado.** Hay un simulador local y un piloto real con Luna, Node.js, SQLite y la API 1.1 de la rama aislada de Quod. El piloto solo procesa unidades T1 y T2 autorizadas en el plan congelado. El despliegue en producción sigue pendiente.

## Qué hace el piloto

- Sincroniza el inventario de obligaciones del ámbito y ejercicio seleccionados.
- Asigna un redactor Luna independiente a cada unidad autorizada.
- Comprueba cada candidato con Quod y conserva la evidencia técnica por obligación.
- Integra en una rama piloto aislada y registra el avance en SQLite para poder reanudarlo.
- Conserva las obligaciones incompletas en unidades residuales. Cada residual necesita su propia entrada autorizada en el plan para que el supervisor lo procese.

Compilar no demuestra corrección jurídica. FORMALIZED significa únicamente que existe código efectivo y que las puertas técnicas aplicables pasaron. No equivale a contrastado, auditado ni validado_aeat. Las dudas legales se registran; una ambigüedad que impide definir la regla se escala sin bloquear otras unidades. Una revisión IA opcional nunca activa un ciclo de reparación por sí sola.

## Frontera

El motor fiscal, las fuentes, los tests y los informes viven en Quod. El contrato 1.0 sigue disponible. El contrato 1.1 de la rama aislada permite enumerar el corpus, preparar una unidad con plan congelado, comprobar un candidato y verificar la evidencia resultante.

Desde la raíz de quod-loop, con el checkout aislado en `tmp/quod-phase1a`:

```sh
node src/cli.ts init --db :memory: --dry-run --json \
  --tools-root tmp/quod-phase1a --data-root tmp/quod-phase1a
node src/cli.ts sync-corpus --db :memory: --dry-run --json \
  --tools-root tmp/quod-phase1a --data-root tmp/quod-phase1a \
  --tax-year 2026 --scopes estatal,galicia,madrid
```

`--tools-root` señala el checkout con `scripts/pipeline_api.py` y `--data-root` el checkout de datos. Se pasan juntos y son excluyentes con `--coverage`. `check-candidate` verifica un commit y registra un manifiesto. `pilot-draft` entrega un esqueleto por unidad al redactor y, al importar su borrador, prepara el commit, verifica el candidato y registra el resultado en Git y SQLite en la rama piloto. [Contrato y comandos](docs/CONTRACTS_AND_CLIS.md#comprobar-un-candidato-preparado).

`node src/cli.ts luna-check --json` comprueba una sesión real de Luna con un borrador sintético. En un piloto autorizado, `run --luna` despacha una lista de unidades a sesiones independientes y registra cada integración tras pasar las puertas de Quod. Con `--watch` supervisa la cola de la rama piloto en primer plano. Añade `--sync --scopes estatal --tax-year 2026` para sincronizar el inventario y `--drain` para salir automáticamente tras verificar las integraciones del plan. `run --dry-run` permite previsualizar la cola. [Ejecutar el planificador piloto](docs/CONTRACTS_AND_CLIS.md#ejecutar-varias-unidades-con-luna).

La ejecución se limita a ramas piloto aisladas hasta aprobación expresa del cambio de producción. No usar saldo de pago por consumo ni fallback no autorizado de OpenCode Go.

## Documentación

- [SPEC](SPEC.md): alcance y algoritmo.
- [Arquitectura](docs/ARCH_AND_COMPONENTS.md): componentes y cambios requeridos en quod.
- [Estados y SQLite](docs/STATE_MACHINE_AND_SQLITE.md): persistencia, leases e integración recuperable.
- [Contratos](docs/CONTRACTS_AND_CLIS.md): interfaces y CLI.
- [Validación y benchmark](docs/VALIDATION_AND_BENCHMARK.md): casos y piloto.
- [Roadmap](docs/ROADMAP_AND_AUDIT_CHECKLIST.md): decisiones y fases.
- [Referencias](docs/REFERENCES_AND_SOURCES.md): evidencia y antecedentes.

