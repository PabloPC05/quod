# ADR-089: Cuota de uso particular en la cesión de un vehículo de empresa de uso mixto

- **Fecha:** 2027-01-02
- **Estado:** Aceptado
- **Artículos afectados:** LIRPF 42.1 y 43.1.1.º b). Módulos `src/lirpf/2026/employment_gross.catala_en.md` (scope `InKindValuation`) y `src/lirpf/2025/employment_gross_2025.catala_en.md` (scope `InKindValuation2025`).
- **Fuentes:**
  - LIRPF `BOE-A-2006-20764`, ejercicios 2025 y 2026, fijada en `sources/MANIFEST.json`.
  - AEAT, Manual práctico de Renta 2025, parte 1, capítulo 3, ejemplo 1 de utilización mixta del vehículo (pp. 216-217): <https://sede.agenciatributaria.gob.es/static_files/Sede/Biblioteca/Manual/Practicos/IRPF/IRPF-2025/ManualRenta2025Parte1_es_es.pdf>.
  - `docs/ADR/003-convenciones-de-modelado.md` §3.d (redondeo único).

## Contexto y ambigüedad detectada

El art. 43.1.1.º b) valora el uso de un vehículo en «el 20 por ciento anual del coste» y no dice qué ocurre si el vehículo se usa también para trabajar. El art. 42.1 define la renta en especie como «la utilización, consumo u obtención, **para fines particulares**, de bienes, derechos o servicios».

Caben dos lecturas:

- **Lectura A (la que tenía el código).** El 20 % se aplica entero siempre que haya algún uso particular.
- **Lectura B (la de la AEAT).** La valoración se limita a la parte de la disponibilidad que es para fines particulares, porque el resto no es renta en especie según el art. 42.1.

## Criterio de la AEAT

El Manual dice que el uso para fines laborales «No constituye retribución en especie» y que la disponibilidad para fines particulares sí, «con independencia de que exista o no utilización efectiva». En su ejemplo: vehículo de 30.000 € con un 30 % de uso laboral y una reducción por eficiencia del 20 %: 6.000 − 1.200 = 4.800 €; «Disponibilidad para fines particulares: (4.800 x 70%) = 3.360»; más 1.300 € de ingreso a cuenta no repercutido, **4.660 €**. Con la lectura A resultaban 6.100 €.

## Decisión adoptada

Se adopta la lectura B en los dos ejercicios.

1. **Entrada nueva `vehicle_private_use_share`** (`decimal`, de 0 a 1): parte de la disponibilidad del vehículo para fines particulares. La aporta quien llama. Vale 1 si la cesión es íntegramente particular, y entonces el resultado es el de antes. Un valor fuera de ese intervalo es un error de quien llama.
2. **Fórmula:** base × 20 % × (1 − reducción por eficiencia, con máximo del 30 %) × cuota particular.
3. **Redondeo único** (ADR 003 §3.d): toda la cadena va en `decimal` y se convierte a `money` una sola vez. El módulo de 2026 encadenaba dos productos sobre `money`; se corrige aquí.
4. **Alcance:** solo `VehicleUse`. La entrega del vehículo no cambia.

## Limitaciones

- La cuota es la **disponibilidad** para fines particulares, no los kilómetros ni los días de uso efectivo. Cómo se acredita es un hecho que queda fuera del modelo.
- Los módulos forales de Navarra y Bizkaia tienen su propia norma y no se tocan.
- La interpretación de la AEAT es un criterio administrativo. Una consulta vinculante o una sentencia en contra obligaría a revisarla.

## Pruebas asociadas

- Tests del Coder en ambos ejercicios: el ejemplo de la AEAT (3.360 € y 4.660 €), cuota 0 (renta 0 €) y un caso de redondeo (30.000,03 €: 3.360,00 € con un redondeo, 3.360,01 € encadenado).
- El ejemplo de la AEAT queda fijado también como caso oficial (`vehiculo-uso-mixto` en `tests/golden_aeat/irpf_official/manual_renta_2025_cases.json`).
- Los tests existentes, los del Oracle incluidos, reciben la entrada nueva con valor 1. Ningún valor esperado cambia.
