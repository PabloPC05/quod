# Visión de producto y arquitectura objetivo de Quod

> Fijado por Pablo el 2026-12-29 tras completar la formalización base (725/725 módulos Catala).

## 1. Propuesta de valor real

Quod **no** pretende ser una calculadora para sumar una nómina simple (para eso Renta WEB es gratuito). Su valor diferencial frente a una IA genérica (probabilística) y frente a Renta WEB (solo liquida lo que el usuario ya sabe introducir) está en cuatro pilares:

1. **Optimización fiscal cuantificada al céntimo:** evalúa combinaciones legales en milisegundos (tributación conjunta vs. individual, aportación óptima a previsión social, deducciones autonómicas compatibles/incompatibles, compensación de pérdidas, salario vs. dividendos en SL) y certifica el ahorro exacto en euros.
2. **Auditoría de declaraciones anteriores (rectificativas):** revisa ejercicios no prescritos (últimos 4 años) para detectar deducciones olvidadas, gastos no aplicados o errores de calificación con respaldo exacto en el BOE.
3. **Planificación multi-impuesto y multi-territorio:** cruza IRPF + Patrimonio + ITSGF + Sociedades + IVA + ISD + ITP/AJD en las 15 CCAA de régimen común y los 4 territorios forales.
4. **Oráculo fiscal determinista y auditable para IA:** garantiza cero alucinaciones aritméticas ni normativas, genera ficheros oficiales válidos (p. ej. XML `Renta2025.xsd`) y emite un **justificante determinista (LaTeX/PDF/Markdown)** que traza cada casilla al artículo literal del BOE y al SHA-256 del módulo ejecutado.

## 2. Separación estricta de responsabilidades: IA vs. Quod

Quod se diseña como una **función determinista pura `F(a, b, …, z)`** cuyos parámetros están tipados y anclados uno a uno a la normativa del BOE:

- **Rol de la IA (capa conversacional y documental, fuera del motor):**
  - Lee PDFs bancarios, certificados y facturas de cualquier entidad (sin necesidad de mantener parsers específicos por banco en Quod).
  - Entrevista al usuario cuando falta un dato.
  - Construye la propuesta estructurada `(a, b, …, z)` acompañada de **página y cita literal** del documento fuente.
  - **Prohibido:** calcular impuestos, redondear cuotas o inventar valores faltantes.
- **Rol de Quod (motor determinista + cortafuegos):**
  - Publica el contrato formal `esquema` de `F(a, b, …, z)` (JSON Schema + artículo exacto del BOE + restricciones e incompatibilidades).
  - Aplica las **4 capas de seguridad** sobre cualquier propuesta:
    1. Cuadre automático de citas literales y sumas contra los totales del documento fuente.
    2. Coherencia por tipo de dato (ej. un reembolso exige fecha y valor de compra; un dividendo, no).
    3. Preguntas concretas solo en lo dudoso, siempre con la opción «no lo sé» (que bloquea la partida hasta aclararla).
    4. Confirmación final expresa con resumen, efecto en euros y página de origen.
  - Ejecuta Catala, declara explícitamente qué parte está `validado_aeat` y qué parte está `auditado`, genera el justificante determinista PDF/LaTeX/Markdown y exporta el fichero oficial listo para importar (sin acceso identificado a la AEAT ni presentación automática).
  - **Descartado:** cruzar datos contra los datos fiscales descargados de la AEAT.

## 3. Interfaz unificada: núcleo Python + CLI local + API HTTP

Las **5 operaciones canónicas** (`esquema`, `leer`, `confirmar`, `calcular`, `justificante`, `exportar`) viven en un único núcleo Python puro, sobre el que se montan adaptadores finos sin duplicar lógica:

| Adaptador | Cuándo usarlo | Ventaja clave |
|---|---|---|
| **CLI local** (`python3 -m engine.cli`) | Uso personal, agentes locales (Codex, Claude Code, Antigravity), automatización en máquina privada | Cero servidores abiertos, permisos `0600`, mínimo consumo de tokens (`--format compact`) |
| **MCP local** (`engine/mcp_server.py`) | Clientes MCP de escritorio | Mismo contrato sobre `stdio` |
| **API HTTP** (FastAPI / OpenAPI sobre las mismas funciones) | Producto web/móvil, asesorías externas, integraciones SaaS o agentes en la nube | Contrato OpenAPI autogenerado (`F(a, b, …, z)`), escalable y desacoplado del frontend |
