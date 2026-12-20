"""Validador mínimo de JSON Schema para los tests (solo biblioteca estándar).

`scripts/collect_reports.validate` no resuelve `$ref` ni `if`/`then`, y `jsonschema` no está en el
`python3` pelado de la puerta `repo-integrity`. Este validador cubre el subconjunto que usan
`engine/schema/*.schema.json`: `$ref` local (`#/$defs/...`), `type`, `enum`, `const`, `required`,
`properties`, `additionalProperties: false`, `items`, `minItems`, `maxItems`, `uniqueItems`,
`minLength`, `minimum`, `pattern`, `anyOf`, `allOf`, `not` y `if`/`then`. Las palabras clave que no conoce se
ignoran, así que **no sustituye** a un validador completo: sirve para que los tests comprueben la
forma de lo que Quod publica sin añadir dependencias.
"""

from __future__ import annotations

import json
import re

_TYPES = {
    "object": lambda v: isinstance(v, dict),
    "array": lambda v: isinstance(v, list),
    "string": lambda v: isinstance(v, str),
    "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
    "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
    "boolean": lambda v: isinstance(v, bool),
    "null": lambda v: v is None,
}


def _resolve(root: dict, ref: str) -> dict:
    if not ref.startswith("#/"):
        raise ValueError(f"$ref no local: {ref}")
    node = root
    for part in ref[2:].split("/"):
        node = node[part]
    return node


def validate(instance: object, schema: dict, root: dict | None = None, path: str = "$") -> list[str]:
    """Incidencias de `instance` frente a `schema` (lista vacía si encaja)."""
    root = schema if root is None else root
    errors: list[str] = []
    if "$ref" in schema:
        errors.extend(validate(instance, _resolve(root, schema["$ref"]), root, path))
    if "type" in schema:
        allowed = [schema["type"]] if isinstance(schema["type"], str) else list(schema["type"])
        if not any(_TYPES[t](instance) for t in allowed):
            return errors + [f"{path}: tipo {type(instance).__name__} no está en {allowed}"]
    if "const" in schema and (instance != schema["const"] or type(instance) is not type(schema["const"])):
        errors.append(f"{path}: se esperaba {schema['const']!r}")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: {instance!r} no está en {schema['enum']}")
    if isinstance(instance, str):
        if len(instance) < schema.get("minLength", 0):
            errors.append(f"{path}: cadena demasiado corta")
        if "pattern" in schema and re.search(schema["pattern"], instance) is None:
            errors.append(f"{path}: no cumple {schema['pattern']!r}")
    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{path}: {instance} < {schema['minimum']}")
    if isinstance(instance, list):
        if len(instance) < schema.get("minItems", 0):
            errors.append(f"{path}: faltan elementos")
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            errors.append(f"{path}: sobran elementos")
        if schema.get("uniqueItems") and len({json.dumps(i, sort_keys=True) for i in instance}) != len(instance):
            errors.append(f"{path}: elementos repetidos")
        if isinstance(schema.get("items"), dict):
            for index, item in enumerate(instance):
                errors.extend(validate(item, schema["items"], root, f"{path}[{index}]"))
    if isinstance(instance, dict):
        properties = schema.get("properties", {})
        for name in schema.get("required", []):
            if name not in instance:
                errors.append(f"{path}: falta `{name}`")
        for name, value in instance.items():
            if name in properties:
                errors.extend(validate(value, properties[name], root, f"{path}.{name}"))
            elif schema.get("additionalProperties") is False:
                errors.append(f"{path}: campo no admitido `{name}`")
    if "anyOf" in schema and not any(not validate(instance, option, root, path) for option in schema["anyOf"]):
        errors.append(f"{path}: no encaja en ninguna alternativa de anyOf")
    if "if" in schema and not validate(instance, schema["if"], root, path) and "then" in schema:
        errors.extend(validate(instance, schema["then"], root, path))
    for option in schema.get("allOf", []):
        errors.extend(validate(instance, option, root, path))
    if "not" in schema and not validate(instance, schema["not"], root, path):
        errors.append(f"{path}: encaja en el esquema de `not`")
    return errors
