"""Puente `ctypes` al backend C de `clerk build` (docs/PLAN.md, Oleada 3).

`clerk build` deja en `_target/c` un `.h` y un `.c` por módulo y un `Makefile` que enlaza un `.so`
por cada `[[target]]` de `clerk.toml`. Este módulo ejecuta esos `.so` desde Python, sin reimplementar
ninguna regla: lee la firma del *scope* del `.h` generado, construye la estructura de entrada con los
constructores del runtime de Catala y lee la estructura de salida.

Cuatro decisiones que se ven en el código:

1. **Nada se escribe a mano por *scope*.** La lista de entradas, su orden y el tipo de cada una se
   leen del `.h` que genera el compilador; una entrada que no exista se rechaza con la lista de las
   que hay, en vez de ignorarse. Añadir un *scope* o un campo no exige tocar el puente.
2. **Los valores son los del runtime C.** `Money` va en céntimos enteros (`mpz`), `Bool` en `int`,
   `Decimal` en fracción exacta (`mpq`), `Date` en `dc_date`, las enumeraciones por **índice de
   declaración** leído de su `.catala_en.md` (el compilador manglea la etiqueta en el `.h`) y los
   `optional`/listas con `catala_option`/`catala_array`. Un tipo que no se sabe leer falla con el
   nombre del campo: no se devuelve una cifra inventada.
3. **El enlace necesita `rpath`.** El `Makefile` generado enlaza `.so` contra `libcatala.so` sin
   `-Wl,-rpath`, así que el cargador no la encuentra desde otro directorio. `ensure()` relinca con
   `LDFLAGS=<los del entorno> -Wl,-rpath,_target/c` la primera vez; los `.so` no se versionan
   (`_target/` está en `.gitignore`).
4. **Los errores del runtime C abortan.** El código generado llama a `catala_error`, que solo hace
   `longjmp` dentro de un `catala_do`; fuera de él, `abort()`. El puente no captura conflictos ni
   condiciones sin valor: los tests no pueden provocarlos en proceso. Es una limitación del backend C
   de Catala 1.3.2, no del puente, y por eso la puerta de conflictos sigue siendo `clerk test`.

Uso:

    LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk build
    LD_LIBRARY_PATH= nix develop --command python3 -c \
        "import sys; sys.path.insert(0, 'engine'); import bridge, vertical_facts as f; \
         print(bridge.evaluate(f.synthetic_case()).value('modelo100_final_tax_due'))"

El módulo expone **la misma álgebra de valores que `vertical_catala`** (`money`, `boolean`, `enum`,
`option`, `array`, `run`, `reading`, `ScopeRun`…), de modo que `evaluate()` no reescribe la cadena
del Modelo 100: enchufa este módulo como backend de `vertical_irpf` y ejecuta exactamente el mismo
cableado sobre el backend C. Así el puente se mide contra el backend de Python en lugar de contra una
copia suya.
"""

from __future__ import annotations

import ctypes
import os
import re
import subprocess
import sys
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterator

import vertical_catala as python_backend
import vertical_coverage as coverage

REPO_ROOT = Path(__file__).resolve().parents[1]
C_DIR = REPO_ROOT / "_target" / "c"
BACKEND = "c"
PACKAGES = (
    "lirpf_2022", "ccaa_2022", "lirpf_2023", "ccaa_2023", "lirpf_2024", "ccaa_2024",
    "lirpf_2025", "ccaa_2025", "lirpf_2026", "ccaa_2026", "isd_2026", "lis_2026", "lsc_2026", "lgss_2026", "iva_2026"
)
LIRPF_PACKAGES = {2025: "lirpf_2025", 2026: "lirpf_2026"}
CCAA_PACKAGES = {2025: "ccaa_2025", 2026: "ccaa_2026"}
LIRPF = "lirpf_2026"
CCAA = "ccaa_2026"


def lirpf_package_for_year(year: int) -> str:
    """Paquete LIRPF anual; no hay degradación a otro ejercicio."""
    try:
        return LIRPF_PACKAGES[int(year)]
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError(f"ejercicio IRPF no soportado: {year!r}") from exc


# Todos los campos de las estructuras generadas son punteros (`CATALA_MONEY`, `CATALA_BOOL`,
# `const CATALA_ARRAY(...)`, `const Módulo__Tipo*`), de modo que una estructura es un vector de
# punteros. El puente comprueba esa premisa al leer cada `.h` y falla si deja de cumplirse.
POINTER_SIZE = ctypes.sizeof(ctypes.c_void_p)


class BridgeUnavailable(RuntimeError):
    """No hay backend C: falta `clerk build` o el `make` de `_target/c`."""


class ScopeError(RuntimeError):
    """El *scope*, una entrada o una salida no existen, o su tipo no se sabe leer."""


def build_command(package: str = LIRPF) -> str:
    """Comando único que produce el backend C que este puente necesita."""
    return (
        "LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk build"
        f" && make -C _target/c libcatala.so {package}.so"
    )


# --------------------------------------------------------------------------- #
# Carga de las bibliotecas compartidas
# --------------------------------------------------------------------------- #

_runtime: ctypes.CDLL | None = None
_libraries: dict[str, ctypes.CDLL] = {}


def available(package: str = LIRPF) -> bool:
    """Si existen la biblioteca del runtime y la del *target* pedido."""
    return (C_DIR / "libcatala.so").is_file() and (C_DIR / f"{package}.so").is_file()


def _build(package: str) -> None:
    """Enlaza los `.so` con `rpath` a `_target/c` (ver nota 3 del docstring)."""
    if not (C_DIR / package).is_dir():
        raise BridgeUnavailable(
            f"falta `_target/c/{package}`: ejecuta `{build_command(package)}`"
        )
    for name in ("libcatala.so", f"{package}.so"):
        (C_DIR / name).unlink(missing_ok=True)
    rpath = f"-Wl,-rpath,{C_DIR}"
    ldflags = " ".join(part for part in (os.environ.get("LDFLAGS", "").strip(), rpath) if part)
    try:
        subprocess.run(
            ["make", "-C", str(C_DIR), f"LDFLAGS={ldflags}", "libcatala.so", f"{package}.so"],
            check=True,
            capture_output=True,
            text=True,
            timeout=900,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        detail = getattr(exc, "stderr", "") or str(exc)
        raise BridgeUnavailable(
            f"no se pudo enlazar `_target/c/{package}.so`; ejecuta `{build_command(package)}` "
            f"dentro de `nix develop`: {detail.strip()[:400]}"
        ) from exc


def _declare_runtime(lib: ctypes.CDLL) -> None:
    """Firma de los constructores y accesores del runtime que usa el puente."""

    def function(name: str, restype: Any, argtypes: list[Any]) -> ctypes.CDLL:
        try:
            found = getattr(lib, name)
        except AttributeError as exc:  # pragma: no cover - runtime de otra versión
            raise BridgeUnavailable(f"el runtime de Catala no expone `{name}`") from exc
        found.restype = restype
        found.argtypes = argtypes
        return found

    void = ctypes.c_void_p
    function("catala_new_money", void, [ctypes.c_long])
    function("catala_new_money_str", void, [ctypes.c_char_p])
    function("catala_new_bool", void, [ctypes.c_int])
    function("catala_new_int", void, [ctypes.c_long])
    function("catala_new_dec_str", void, [ctypes.c_char_p])
    function("catala_new_date", void, [ctypes.c_long, ctypes.c_ulong, ctypes.c_ulong])
    function("catala_some", void, [void])
    function("catala_free_all", None, [])
    function("dc_date_year", ctypes.c_long, [void])
    function("dc_date_month", ctypes.c_ulong, [void])
    function("dc_date_day", ctypes.c_ulong, [void])
    # GMP se resuelve a través de `libcatala.so` (es su DT_NEEDED), así que no hace falta localizar
    # `libgmp` por separado; los símbolos públicos de GMP llevan el prefijo `__gmp`.
    function("__gmpz_sizeinbase", ctypes.c_size_t, [void, ctypes.c_int])
    function("__gmpz_get_str", void, [ctypes.c_char_p, ctypes.c_int, void])
    function("__gmpq_get_str", void, [ctypes.c_char_p, ctypes.c_int, void])


def runtime_library() -> ctypes.CDLL:
    """El runtime de Catala, cargado en global para que los `.so` de cada *target* lo resuelvan."""
    global _runtime
    if _runtime is not None:
        return _runtime
    if not (C_DIR / "libcatala.so").is_file():
        raise BridgeUnavailable(f"falta `_target/c/libcatala.so`: ejecuta `{build_command()}`")
    try:
        lib = ctypes.CDLL(str(C_DIR / "libcatala.so"), mode=ctypes.RTLD_GLOBAL)
    except OSError as exc:  # pragma: no cover - entorno sin glibc compatible
        raise BridgeUnavailable(f"no se pudo cargar `libcatala.so`: {exc}") from exc
    _declare_runtime(lib)
    _runtime = lib
    return lib


def ensure(package: str = LIRPF) -> ctypes.CDLL:
    """Carga la biblioteca del *target*; si no está enlazada, la enlaza. Idempotente."""
    if package in _libraries:
        return _libraries[package]
    runtime_library()
    try:
        lib = ctypes.CDLL(str(C_DIR / f"{package}.so"))
    except OSError:
        _build(package)
        runtime_library()  # el `make` reescribe también `libcatala.so`
        try:
            lib = ctypes.CDLL(str(C_DIR / f"{package}.so"))
        except OSError as exc:
            raise BridgeUnavailable(
                f"no se pudo cargar `_target/c/{package}.so`: {exc}"
            ) from exc
    _libraries[package] = lib
    return lib


def free() -> None:
    """Libera el montón del runtime. Invalida los punteros de los resultados ya obtenidos."""
    runtime_library().catala_free_all()


# --------------------------------------------------------------------------- #
# Álgebra de valores
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Value:
    """Puntero del runtime C y los objetos de Python que tienen que seguir vivos en la llamada."""

    pointer: int
    keepalive: tuple[Any, ...] = ()


def _pointer(value: int | None) -> ctypes.c_void_p:
    return ctypes.c_void_p(None if value is None else int(value))


def money(cents: int) -> Value:
    """`money` del runtime: `mpz` en céntimos enteros (el redondeo es del modelo, no del puente)."""
    return Value(int(runtime_library().catala_new_money_str(str(int(cents)).encode())))


def boolean(value: bool) -> Value:
    return Value(int(runtime_library().catala_new_bool(1 if value else 0)))


def integer(value: int) -> Value:
    return Value(int(runtime_library().catala_new_int(int(value))))


def decimal(value: str) -> Value:
    """Fracción exacta a partir de su texto (`"0.15"` o `"15/100"`), sin pasar por `float`."""
    text = str(value).strip()
    if "/" in text:
        fraction = text
    elif "." in text:
        units, _, decimals = text.partition(".")
        sign = "-" if units.startswith("-") else ""
        units = units.lstrip("-")
        fraction = f"{sign}{int(units + decimals)}/{10 ** len(decimals)}"
    else:
        fraction = f"{int(text)}/1"
    return Value(int(runtime_library().catala_new_dec_str(fraction.encode())))


def date(year: int, month: int, day: int) -> Value:
    return Value(int(runtime_library().catala_new_date(int(year), int(month), int(day))))


class _Array(ctypes.Structure):
    """`catala_array`: tamaño más vector de punteros."""

    _fields_ = [("size", ctypes.c_size_t), ("elements", ctypes.POINTER(ctypes.c_void_p))]


def array(items: list[Value]) -> Value:
    elements = (ctypes.c_void_p * len(items))(*[item.pointer for item in items])
    struct = _Array(len(items), elements)
    return Value(ctypes.addressof(struct), (struct, elements, tuple(items)))


def structure(module_name: str, type_name: str, package: str = LIRPF, **fields: Any) -> Value:
    """Construye una estructura Catala usando el orden de campos del header generado."""
    header = _header(package, module_name).read_text(encoding="utf-8")
    token = f"{_mangle(module_name)}__{type_name}"
    declarations = _struct_body(header, token)
    expected: list[tuple[str, str]] = []
    prefix = token.split("__", 1)[0] + "__"
    for declaration in declarations:
        field_name, field_type = _classify(declaration)
        if field_name.startswith(prefix):
            field_name = field_name[len(prefix):]
        expected.append((field_name, _kind(field_type, package)))
    if any(field_name == "code" for field_name, _ in expected):
        raise ScopeError(f"{module_name}.{type_name} es una enumeración, no una estructura")
    missing, unknown = set(n for n, _ in expected) - set(fields), set(fields) - set(n for n, _ in expected)
    if missing or unknown:
        raise ScopeError(f"{module_name}.{type_name}: campos ausentes {sorted(missing)}, desconocidos {sorted(unknown)}")
    keepalive: list[Any] = []
    slots = (ctypes.c_void_p * len(expected))()
    for index, (field_name, kind) in enumerate(expected):
        value = fields[field_name]
        if not hasattr(value, "pointer"):
            raise ScopeError(f"{module_name}.{type_name}.{field_name}: se esperaba un valor Catala")
        slots[index] = value.pointer
        keepalive.extend(getattr(value, "keepalive", ()))
        keepalive.append(value)
    return Value(ctypes.addressof(slots), (slots, *keepalive))


def option(value: Value | None) -> Value:
    """`optional of X`: `Absent` es el global `catala_none`, `Present` un `catala_some`."""
    lib = runtime_library()
    if value is None:
        address = ctypes.addressof(ctypes.c_int.in_dll(lib, "catala_none"))
        return Value(address)
    return Value(int(lib.catala_some(_pointer(value.pointer))), (value,))


# --------------------------------------------------------------------------- #
# Enumeraciones
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class EnumType:
    """Una enumeración de un módulo, con sus etiquetas en el orden de declaración."""

    module: str
    name: str
    package: str = LIRPF

    def labels(self) -> tuple[str, ...]:
        """Etiquetas en orden. Se leen del `.catala_en.md`: el compilador las manglea en el `.h`."""
        path = python_backend.module_path(self.module)
        if path is None:
            raise ScopeError(f"no se encuentra el módulo {self.module} en `src/`")
        text = path.read_text(encoding="utf-8")
        match = re.search(
            rf"^declaration enumeration {re.escape(self.name)}:\s*$", text, re.MULTILINE
        )
        if match is None:
            raise ScopeError(f"{self.module} no declara la enumeración {self.name}")
        labels: list[str] = []
        for line in text[match.end() :].splitlines():
            stripped = line.strip()
            if stripped.startswith("--"):
                labels.append(stripped[2:].strip())
            elif stripped and not stripped.startswith("#"):
                break  # se acabó el bloque: ni comentario ni variante
        if not labels:  # pragma: no cover - comprobador de regresión
            raise ScopeError(f"la enumeración {self.module}.{self.name} no tiene variantes")
        return tuple(labels)


class ModuleRef:
    """Referencia a un módulo generado; el atributo es una enumeración (`vc.module(…)`)."""

    def __init__(self, name: str, package: str = LIRPF) -> None:
        self.name = name
        self.package = package

    def __getattr__(self, attribute: str) -> EnumType:
        if attribute.startswith("_"):
            raise AttributeError(attribute)
        return EnumType(self.name, attribute, self.package)


_modules: dict[tuple[str, str], ModuleRef] = {}


def module(name: str, package: str = LIRPF) -> ModuleRef:
    """Módulo generado del proyecto (`Fiscal_types`, `Capital_gains_rules`…)."""
    key = (name, package)
    if key not in _modules:
        _modules[key] = ModuleRef(name, package)
    return _modules[key]


class _EnumValue(ctypes.Structure):
    """`struct { enum code; union { … } payload; }` de una enumeración sin contenido."""

    _fields_ = [("code", ctypes.c_int), ("payload", ctypes.c_void_p)]


def enum(cls: EnumType, label: str) -> Value:
    """Variante de una enumeración por **etiqueta** (no por nombre C mangleado)."""
    labels = cls.labels()
    if label not in labels:
        raise ScopeError(
            f"{cls.module}.{cls.name} no tiene la variante {label!r} "
            f"(las que hay: {', '.join(labels)})"
        )
    value = _EnumValue(labels.index(label), ctypes.c_void_p())
    return Value(ctypes.addressof(value), (value,))


# --------------------------------------------------------------------------- #
# Firma de los *scopes* leída del `.h` generado
# --------------------------------------------------------------------------- #

_POINTER_KINDS = {
    "CATALA_MONEY": "money",
    "CATALA_BOOL": "boolean",
    "CATALA_INT": "integer",
    "CATALA_DEC": "decimal",
    "CATALA_DATE": "date",
    "CATALA_DURATION": "duration",
    "CATALA_UNIT": "unit",
}
_STRUCT_RE = r"typedef struct {name} \{{(.*?)\}} {name};"


@dataclass(frozen=True)
class Spec:
    """Firma de un *scope*: nombre de la función C y tipos de entrada y salida, en orden."""

    function: str
    inputs: tuple[tuple[str, str], ...]
    outputs: tuple[tuple[str, str], ...]

    @property
    def input_names(self) -> tuple[str, ...]:
        return tuple(name for name, _ in self.inputs)


def _snake(scope: str) -> str:
    out: list[str] = []
    for index, char in enumerate(scope):
        if char.isupper() and index and not scope[index - 1].isupper():
            out.append("_")
        out.append(char.lower())
    return "".join(out)


def _header(package: str, module_name: str) -> Path:
    ensure(package)
    path = C_DIR / package / f"{module_name}.h"
    if not path.is_file():
        raise ScopeError(
            f"`clerk build` no generó `{path.relative_to(REPO_ROOT)}`; "
            f"¿está el módulo en `clerk.toml`?"
        )
    return path


def _struct_body(text: str, struct_name: str) -> list[str]:
    """Sentencias de una `typedef struct` (`tipo nombre;`), con los saltos de línea ya unidos."""
    match = re.search(
        rf"typedef struct {re.escape(struct_name)} \{{(.*?)\n\}} {re.escape(struct_name)};",
        text,
        re.DOTALL,
    )
    if match is None:
        raise ScopeError(f"el `.h` no declara la estructura {struct_name}")
    body = " ".join(match.group(1).split())
    return [statement.strip() for statement in body.split(";") if statement.strip()]


def _classify(statement: str) -> tuple[str, str]:
    """(nombre del campo, tipo) de una sentencia `tipo campo` de la estructura generada."""
    match = re.match(r"^(.*?)([A-Za-z_][A-Za-z0-9_]*)$", statement)
    if match is None:  # pragma: no cover - no debería ocurrir con el código del compilador
        raise ScopeError(f"no se entiende el campo «{statement}» de la estructura generada")
    return match.group(2), " ".join(match.group(1).split())


def _kind(type_text: str, package: str = LIRPF) -> str:
    """Tipo del puente para escalares, enums, estructuras y contenedores Catala recursivos."""
    text = type_text.strip()
    while text.endswith("*"):
        text = text[:-1].strip()
    if text.startswith("const "):
        text = text[len("const ") :].strip()
    if text in _POINTER_KINDS:
        return _POINTER_KINDS[text]
    for macro, prefix in (("CATALA_ARRAY(", "array:"), ("CATALA_OPTION(", "option:")):
        if text.startswith(macro) and text.endswith(")"):
            inner = text[len(macro):-1].strip()
            if inner.endswith("*"):
                inner = inner[:-1].strip()
                return prefix + _named_kind(inner, package)
            return prefix + _kind(inner, package)
    if re.fullmatch(r"[A-Za-z0-9_]+__[A-Za-z0-9_]+", text):
        return _named_kind(text, package)
    return f"unsupported:{text}"


def _find_type_body(token: str, package: str) -> str:
    directory = C_DIR / package
    if directory.is_dir():
        for header in directory.glob("*.h"):
            text = header.read_text(encoding="utf-8")
            if f"typedef struct {token} " in text:
                return " ".join(_struct_body(text, token))
    raise ScopeError(f"no se encuentra el tipo Catala {token} en {package}")


def _named_kind(token: str, package: str) -> str:
    """Generated enum and structure pointers share syntax; their declarations disambiguate them."""
    try:
        body = _find_type_body(token, package)
    except ScopeError:
        return f"struct:{token}"
    return f"enum:{token}" if re.search(r"\benum\s+\w+__code\s+code\b", " ".join(body.split())) else f"struct:{token}"


def _is_pointer(type_text: str) -> bool:
    """Toda la estructura generada es un vector de punteros; se comprueba, no se supone.

    Los tipos base (`CATALA_MONEY`, `CATALA_BOOL`, `CATALA_DEC`…) son alias de puntero del runtime y
    las enumeraciones y estructuras viajan como `const Módulo__Tipo*`. Una estructura **por valor**
    (sin `*`) rompería el modelo de «vector de punteros» y se rechaza aquí.
    """
    text = type_text.strip()
    if text.startswith("const "):
        text = text[len("const ") :].strip()
    return text.startswith("CATALA_") or text.endswith("*")


_specs: dict[tuple[str, str, str], Spec] = {}


def scope_spec(module_name: str, scope: str, package: str = LIRPF) -> Spec:
    """Firma del *scope* leída del `.h`: nombres y tipos, en el orden que fija el compilador."""
    key = (package, module_name, scope)
    if key in _specs:
        return _specs[key]
    text = _header(package, module_name).read_text(encoding="utf-8")
    input_struct = f"{_mangle(module_name)}__{scope}_in"
    if f"typedef struct {input_struct} " not in text:
        found = re.search(r"typedef struct ([A-Za-z0-9_]+)__" + re.escape(scope) + r"_in ", text)
        if found is None:
            raise ScopeError(f"`{module_name}.h` no declara la estructura de entrada de {scope}")
        input_struct = found.group(0).split()[2]
    prefix = input_struct.split("__")[0]
    output_struct = f"{prefix}__{scope}"
    inputs: list[tuple[str, str]] = []
    for statement in _struct_body(text, input_struct):
        name, type_text = _classify(statement)
        if not _is_pointer(type_text):
            raise ScopeError(
                f"{module_name}.{scope}: la entrada {name} no es un puntero ({type_text}); "
                "el puente no sabe construir estructuras por valor"
            )
        # El compilador prefija el módulo y sufija `_in`; el *scope* las llama sin nada de eso.
        if name.startswith(f"{prefix}__"):
            name = name[len(prefix) + 2 :]
        if name.endswith("_in"):
            name = name[: -len("_in")]
        inputs.append((name, _kind(type_text, package)))
    outputs: list[tuple[str, str]] = []
    for statement in _struct_body(text, output_struct):
        name, type_text = _classify(statement)
        if not _is_pointer(type_text):
            raise ScopeError(
                f"{module_name}.{scope}: la salida {name} no es un puntero ({type_text}); "
                "el puente no sabe leer estructuras por valor"
            )
        outputs.append((name[len(prefix) + 2 :], _kind(type_text, package)))
    spec = Spec(f"{prefix}__{_snake(scope)}", tuple(inputs), tuple(outputs))
    _specs[key] = spec
    return spec


# --------------------------------------------------------------------------- #
# Lectura de valores
# --------------------------------------------------------------------------- #


class Money(int):
    """`money` leído: céntimos como `int` y el puntero del runtime para poder reenviarlo.

    La cadena pasa salidas de un *scope* como entradas del siguiente (`expenses.deductible_…`), y
    en el `.so` cada importe es un `mpz` del montón de Catala: el número y su puntero viajan juntos.
    """

    pointer: int

    def __new__(cls, cents: int, pointer: int) -> "Money":
        value = super().__new__(cls, cents)
        value.pointer = pointer
        return value


@dataclass(frozen=True)
class Boolean:
    """`Bool` del runtime con la misma superficie que el backend de Python (`.value`)."""

    value: bool
    pointer: int = 0

    def __bool__(self) -> bool:
        return self.value


@dataclass(frozen=True)
class Rational:
    """`Decimal` del runtime como fracción exacta (`"7/100"`), sin pasar por `float`."""

    text: str
    pointer: int = 0

    def to_json(self) -> str:
        return f'"{self.text}"'

    def __str__(self) -> str:
        return self.text


@dataclass(frozen=True)
class StructValue:
    """Vista perezosa y reenviable de una estructura generada por Catala."""

    package: str
    token: str
    pointer: int

    @property
    def keepalive(self) -> tuple[()]:
        return ()

    def __getattr__(self, attribute: str) -> Any:
        if attribute.startswith("_"):
            raise AttributeError(attribute)
        body = _find_type_body(self.token, self.package)
        prefix = self.token.split("__", 1)[0] + "__"
        for index, declaration in enumerate(body.split(";")):
            if not declaration.strip():
                continue
            name, type_text = _classify(declaration.strip())
            name = name[len(prefix):] if name.startswith(prefix) else name
            if name == attribute:
                ptr = ctypes.c_void_p.from_address(self.pointer + index * POINTER_SIZE).value
                return _read(_kind(type_text, self.package), ptr, self.package)
        raise AttributeError(attribute)


def _mpz_text(pointer: int) -> str:
    lib = runtime_library()
    size = int(lib.__gmpz_sizeinbase(_pointer(pointer), 10)) + 2
    buffer = ctypes.create_string_buffer(size)
    lib.__gmpz_get_str(buffer, 10, _pointer(pointer))
    return buffer.value.decode()


_libc = ctypes.CDLL(None)
_libc.free.argtypes = [ctypes.c_void_p]
_libc.free.restype = None


def _mpq_text(pointer: int) -> str:
    lib = runtime_library()
    raw = lib.__gmpq_get_str(None, 10, _pointer(pointer))
    try:
        return ctypes.string_at(raw).decode()
    finally:
        _libc.free(_pointer(raw))


def _read(kind: str, pointer: int, package: str) -> Any:
    """Valor de Python de una salida, según el tipo que declara el `.h` de su paquete.

    Los importes se devuelven como `Money` (un `int` con el puntero del runtime): así la cadena
    puede pasarlos como entrada del *scope* siguiente sin volver a construirlos y sin convertir
    nada a `float`.
    """
    if kind == "money":
        return Money(int(_mpz_text(pointer)), pointer)
    if kind == "integer":
        return Money(int(_mpz_text(pointer)), pointer)
    if kind == "boolean":
        return Boolean(bool(ctypes.c_int.from_address(pointer).value), pointer)
    if kind == "decimal":
        return Rational(_mpq_text(pointer), pointer)
    if kind == "date":
        lib = runtime_library()
        return (
            int(lib.dc_date_year(_pointer(pointer))),
            int(lib.dc_date_month(_pointer(pointer))),
            int(lib.dc_date_day(_pointer(pointer))),
        )
    if kind.startswith("enum:"):
        module_token, name = kind[len("enum:") :].split("__", 1)
        code = ctypes.c_int.from_address(pointer).value
        enum_type = enum_type_from_c(package, module_token, name)
        labels = enum_type.labels()
        if not 0 <= code < len(labels):  # pragma: no cover - comprobador de regresión
            raise ScopeError(f"{enum_type.name}: código {code} fuera de la enumeración")
        return labels[code]
    if kind.startswith("struct:"):
        return StructValue(package, kind[len("struct:"):], pointer)
    if kind.startswith("array:"):
        inner = kind[len("array:"):]
        raw = _Array.from_address(pointer)
        return [_read(inner, int(raw.elements[i]), package) for i in range(raw.size)]
    if kind.startswith("option:"):
        # Catala 1.3.2 represents an option as a pointer to { is_present, value }.
        class _Option(ctypes.Structure):
            _fields_ = [("is_present", ctypes.c_int), ("value", ctypes.c_void_p)]
        raw = _Option.from_address(pointer)
        return None if not raw.is_present or not raw.value else _read(kind[len("option:"):], int(raw.value), package)
    raise ScopeError(f"el puente no sabe leer una salida de tipo {kind}")


_module_of_token: dict[tuple[str, str], ModuleRef | None] = {}


def enum_type_from_c(package: str, module_token: str, name: str) -> EnumType:
    """Enumeración a partir del nombre C del módulo (`FiscalTypes` -> `Fiscal_types`).

    Se busca en el paquete del *target* que devolvió el valor: cada `.so` trae su propia copia de
    los módulos compartidos y las enumeraciones de un paquete no son las del otro.
    """
    key = (package, module_token)
    if key not in _module_of_token:
        directory = C_DIR / package
        found: str | None = None
        if directory.is_dir():
            for header in sorted(directory.glob("*.h")):
                text = header.read_text(encoding="utf-8")[:8192]
                match = re.search(r"typedef struct ([A-Za-z0-9_]+)__", text)
                if match is not None and match.group(1) == module_token:
                    found = header.stem
                    break
        _module_of_token[key] = None if found is None else ModuleRef(found, package)
    ref = _module_of_token[key]
    if ref is None:
        raise ScopeError(
            f"no se sabe qué módulo de {package} declara la enumeración {module_token}__{name}"
        )
    return EnumType(ref.name, name, package)


def _mangle(module_name: str) -> str:
    """Nombre C del módulo: `Filing_obligation_and_modelo100` -> `FilingObligationAndModelo100`."""
    return "".join(part[:1].upper() + part[1:] for part in module_name.split("_"))


@dataclass(frozen=True)
class Result:
    """Estructura de salida de un *scope*, con lectura perezosa campo a campo."""

    package: str
    module: str
    scope: str
    address: int
    outputs: tuple[tuple[str, str], ...]

    def __getattr__(self, attribute: str) -> Any:
        if attribute.startswith("_"):
            raise AttributeError(attribute)
        for index, (name, kind) in enumerate(self.outputs):
            if name == attribute:
                pointer = ctypes.c_void_p.from_address(self.address + index * POINTER_SIZE).value
                return _read(kind, pointer, self.package)
        raise ScopeError(
            f"{self.module}.{self.scope} no publica {attribute!r} "
            f"(salidas: {', '.join(name for name, _ in self.outputs)})"
        )


# --------------------------------------------------------------------------- #
# Ejecución y evidencia
# --------------------------------------------------------------------------- #


def run(module_name: str, scope: str, package: str = LIRPF, **inputs: Any) -> Result:
    """Ejecuta un *scope* del `.so` y devuelve su estructura de salida.

    Las entradas se nombran como en el *scope* (el `.h` les añade `_in`), tienen que estar todas y
    ninguna de más: un nombre desconocido se rechaza con la lista de los que hay.
    """
    spec = scope_spec(module_name, scope, package)
    names = spec.input_names
    unknown = sorted(set(inputs) - set(names))
    if unknown:
        raise ScopeError(
            f"{module_name}.{scope}: entradas desconocidas: {', '.join(unknown)} "
            f"(las que hay: {', '.join(names)})"
        )
    missing = sorted(set(names) - set(inputs))
    if missing:
        raise ScopeError(f"{module_name}.{scope}: faltan entradas: {', '.join(missing)}")
    keepalive: list[Any] = []
    raw = (ctypes.c_void_p * len(names))()
    for index, name in enumerate(names):
        value = inputs[name]
        pointer = getattr(value, "pointer", None)
        if pointer is None:
            raise ScopeError(
                f"{module_name}.{scope}: la entrada {name} no es un valor del puente; "
                "usa money(), boolean(), integer(), decimal(), date(), array(), option(), enum() "
                "o la salida de otro *scope*"
            )
        raw[index] = pointer
        keepalive.extend(getattr(value, "keepalive", ()))
    function = getattr(ensure(package), spec.function, None)
    if function is None:
        raise ScopeError(f"{package} no expone la función C {spec.function}")
    function.restype = ctypes.c_void_p
    function.argtypes = [ctypes.POINTER(ctypes.c_void_p)]
    address = function(raw)
    if not address:  # pragma: no cover - el código generado aborta antes de devolver NULL
        raise ScopeError(f"{module_name}.{scope} devolvió un puntero nulo")
    return Result(package, module_name, scope, int(address), spec.outputs)


@dataclass(frozen=True)
class ScopeRun:
    """Resultado de un *scope*: su salida y la evidencia que la respalda (backend `c`)."""

    module: str
    scope: str
    output: str
    value: int | None
    is_money: bool = True
    coverage_state: str = ""
    rate_text: str = ""

    def evidence(self, detail: str) -> Any:
        import vertical_states as states

        return states.Evidence(
            kind="catala",
            reference=f"{self.module}.{self.scope}.{self.output}",
            detail=detail,
            module=python_backend.relative_module_path(self.module) or self.module,
            scope=self.scope,
            output=self.output,
            coverage_state=self.coverage_state,
            backend=BACKEND,
            module_sha256=python_backend.module_sha256(self.module),
            commit=python_backend.repo_commit(),
            value_cents=self.value if self.is_money else None,
        )


def relative_module_path(name: str) -> str:
    return python_backend.relative_module_path(name)


def module_sha256(name: str) -> str:
    return python_backend.module_sha256(name)


def reading(module_name: str, scope: str, result: Result, output: str) -> ScopeRun:
    """Salida monetaria de una estructura ya calculada, con su estado de cobertura."""
    value = getattr(result, output)
    if not isinstance(value, int):
        raise ScopeError(f"{module_name}.{scope}.{output} no es un importe monetario")
    state = coverage.state_of(python_backend.relative_module_path(module_name))
    return ScopeRun(
        module=module_name,
        scope=scope,
        output=output,
        value=value,
        coverage_state=state or "",
    )


def reading_decimal(module_name: str, scope: str, result: Result, output: str) -> ScopeRun:
    """Salida fraccionaria (un tipo), con la fracción exacta del runtime (`\"7/100\"`)."""
    value = getattr(result, output)
    if not isinstance(value, Rational):
        raise ScopeError(f"{module_name}.{scope}.{output} no es una fracción del puente")
    state = coverage.state_of(python_backend.relative_module_path(module_name))
    return ScopeRun(
        module=module_name,
        scope=scope,
        output=output,
        value=None,
        is_money=False,
        coverage_state=state or "",
        rate_text=value.text,
    )


# --------------------------------------------------------------------------- #
# Perfil completo sobre el backend C
# --------------------------------------------------------------------------- #


@contextmanager
def as_backend() -> Iterator[Any]:
    """Enchufa este módulo como backend de `vertical_irpf` durante el bloque.

    Es el único punto que toca otro módulo: la cadena del Modelo 100 se cablea una sola vez en
    `vertical_irpf`, y así la ejecución sobre C se mide contra la de Python en lugar de contra una
    segunda copia del cableado que podría divergir sin que nadie lo note.
    """
    import vertical_irpf

    previous = vertical_irpf.vc
    vertical_irpf.vc = sys.modules[__name__]
    try:
        yield vertical_irpf
    finally:
        vertical_irpf.vc = previous


def evaluate(case: Any) -> Any:
    """Evalúa el perfil completo (rentas → `Modelo100StateReturn` + cierre autonómico) en C.

    Devuelve el mismo `vertical_irpf.Assessment` que el backend de Python, así que cada término
    conserva su evidencia y el puente no puede publicar una cifra que la cadena no haya calculado.
    """
    ensure(LIRPF)
    ensure(CCAA)
    with as_backend() as irpf:
        return irpf.assess(case)
