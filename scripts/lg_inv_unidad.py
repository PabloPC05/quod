#!/usr/bin/env python3
"""Normalización compartida de unidad normativa (`article` + `unit_path`) para la línea INV19.

Mantiene internamente separados la clave del precepto (`article`, p. ej. `art-14`, `art-684-2`,
`dt-13`) y la ruta de apartados/letras (`unit_path`, p. ej. `("2",)`, `("3.ª", "a")`), aceptando
al entrar las referencias antiguas equivalentes (`art-14.2`, `LEY_A#art-14.2`, `art-14` + `["2"]`,
`art-7.º`, `dt-13.ª`).

Sin dependencias pesadas (stdlib pura) para que puedan compartirla el integrador
(`lg_inv_integra.py`), remisiones (`lg_inv_remisiones.py`) y cualquier consumidor de la línea.
"""

from __future__ import annotations

from typing import Sequence

#: Marcas de ordinal que el BOE escribe pegadas al número del precepto (`art-7.º`, `DT 13.ª`)
#: o del apartado (`3.ª`).
MARCAS_DE_ORDINAL = frozenset({"º", "ª"})


def tramos_de_apartado(apartado: str) -> list[str]:
    """`3.ª.a` → `["3.ª", "a"]`; una marca de ordinal suelta no abre tramo.

    El ordinal del BOE lleva un punto dentro (`3.ª`), así que partir por el punto sin más publica
    `["3", "ª"]`, que no es apartado ni letra. La marca se pega al número que la precede. Una marca
    **sin número delante** (`art-7.º`, `dt-13.ª`) es el ordinal del propio precepto, no una unidad.
    """
    tramos: list[str] = []
    for segmento in str(apartado or "").split("."):
        limpio = segmento.strip()
        if not limpio:
            continue
        if limpio in MARCAS_DE_ORDINAL:
            if tramos:
                tramos[-1] = f"{tramos[-1]}.{limpio}"
            continue
        tramos.append(limpio)
    return tramos


def normalizar_tramos(tramos: Sequence[str] | None) -> list[str]:
    """Normaliza una secuencia de tramos de `unit_path` sin partir ni duplicar ordinales."""
    salida: list[str] = []
    for raw in tramos or ():
        texto = str(raw).strip()
        if not texto:
            continue
        for segmento in texto.split("."):
            limpio = segmento.strip()
            if not limpio:
                continue
            if limpio in MARCAS_DE_ORDINAL:
                if salida:
                    salida[-1] = f"{salida[-1]}.{limpio}"
                continue
            salida.append(limpio)
    return salida


def separar_referencia(
    article: str | None,
    unit_path: Sequence[str] | None = None,
    *,
    estricto: bool = False,
) -> tuple[str | None, str | None, tuple[str, ...]]:
    """Separa `(prefijo_norma, clave_precepto, unit_path)` aceptando formas legadas equivalentes.

    Ejemplos:
    - `("art-14.2", None)` → `(None, "art-14", ("2",))`
    - `("art-14.2", [])` → `(None, "art-14", ("2",))`
    - `("LEY_A#art-14.2", [])` → `("LEY_A", "art-14", ("2",))`
    - `("art-14", ["2"])` → `(None, "art-14", ("2",))`
    - `("art-14.2", ["2"])` → `(None, "art-14", ("2",))`
    - `("art-7.º", [])` → `(None, "art-7", ())`
    - `(None, [])` → `(None, None, ())`

    Si `estricto=True` y `article` trae un sufijo de unidad distinto al `unit_path` declarado
    (p. ej. `art-14.2` con `unit_path=["3"]`), lanza `ValueError` en lugar de silenciar el conflicto.
    """
    tramos_declarados = normalizar_tramos(unit_path)
    if article is None:
        return None, None, tuple(tramos_declarados)
    texto = str(article).strip()
    if not texto:
        return None, None, tuple(tramos_declarados)

    prefijo: str | None = None
    cuerpo = texto
    if "#" in texto:
        izq, der = texto.split("#", 1)
        prefijo = izq.strip() or None
        cuerpo = der.strip()
    if not cuerpo:
        return prefijo, None, tuple(tramos_declarados)

    partes = cuerpo.split(".")
    clave = partes[0].strip()
    tramos_en_article = normalizar_tramos(partes[1:])

    if tramos_declarados and tramos_en_article and tramos_declarados != tramos_en_article:
        if estricto:
            raise ValueError(
                f"unidad contradictoria: `article` declara {tramos_en_article!r} "
                f"y `unit_path` declara {tramos_declarados!r}"
            )
        ruta = tuple(tramos_declarados)
    elif tramos_declarados:
        ruta = tuple(tramos_declarados)
    else:
        ruta = tuple(tramos_en_article)
    return prefijo, clave or None, ruta


def clave_unidad(
    source_id: str | None,
    article: str | None,
    unit_path: Sequence[str] | None = None,
    *,
    version: str | None = None,
    estricto: bool = False,
) -> tuple[str, str, str, tuple[str, ...]]:
    """Clave canónica `(source_id, version, article, unit_path)` sin duplicados por formato legado.

    `14.2` y `14` + apartado `2` de la misma norma y versión producen exactamente la misma tupla;
    `14.3`, otra norma u otra versión producen tuplas distintas.
    """
    prefijo, clave, ruta = separar_referencia(article, unit_path, estricto=estricto)
    norma = str(source_id or prefijo or "").strip()
    ver = str(version or "").strip()
    return (norma, ver, clave or "", ruta)
