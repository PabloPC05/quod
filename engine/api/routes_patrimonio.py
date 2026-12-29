"""Borradores parciales y acceso al catálogo de fuentes y scopes de Quod."""

from __future__ import annotations

import hashlib
import json
import re
import sys
import tomllib
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import date
from fractions import Fraction
from functools import lru_cache
from types import ModuleType
from typing import get_args, get_origin

from fastapi import APIRouter, HTTPException, Query

from engine import modelos_otros_export as export
from scripts import generate_symbol_index as symbols

from .schemas_patrimonio import (
    CatalogExecuteRequest, CatalogExecuteResponse, CatalogModuleDetail, CatalogModuleSummary,
    CatalogScopeSchema, IsdRequest, IsdResponse, Patrimonio714Request, Patrimonio714Response,
)

router = APIRouter(prefix="/v1", tags=["Patrimonio, ISD y Catálogo Universal Catala"])
vc = export.vc


@contextmanager
def _backend(package):
    try:
        vc.ensure(package)
        import catala_runtime as rt

        try:
            yield rt
        except rt.CatalaError as exc:
            raise HTTPException(422, f"Catala {type(exc).__name__}: {exc.message}") from exc
    except (vc.BridgeUnavailable, ImportError) as exc:
        raise HTTPException(503, f"Backend Catala no disponible. Ejecuta {vc.build_command()}") from exc
    except (ValueError, vc.ScopeError, ArithmeticError) as exc:
        raise HTTPException(422, str(exc)) from exc


@router.post("/patrimonio/714/liquidar", response_model=Patrimonio714Response)
def liquidar_patrimonio(request: Patrimonio714Request):
    """Calcula IP e ITSGF de 2026 con la plantilla parcial del 714 de 2025."""
    with _backend("lirpf_2026"):
        return export.draft("patrimonio714", request.model_dump())


@router.post("/isd/liquidar", response_model=IsdResponse, response_model_exclude_unset=True)
def liquidar_isd(request: IsdRequest):
    """Calcula donaciones y sucesiones simples. En sucesiones de Madrid llega hasta la cuota previa."""
    with _backend("lirpf_2026"):
        if request.operation == "donation":
            return export.draft("isd", request.model_dump(exclude={"operation"}, exclude_unset=True))
        with export._record_scopes() as calls:
            values = _inheritance(request)
        gaps = []
        if request.region == "madrid":
            gaps.append("Base liquidable aportada. Pendiente la bonificación mortis causa del art. 25.1 DL 1/2010 Madrid.")
        return dict(year=2026, status="borrador_parcial", unit="EUR_cent", model="650",
                    region=request.region, boxes={}, values=values, trace=export._trace(calls), gaps=gaps)


def _inheritance(case: IsdRequest) -> dict:
    """Sucesión individual desde la base imponible. Sin seguros, acumulaciones ni bienes especiales."""
    package = "isd_2026" if case.region == "state" else "ccaa_2026"
    state = "Isd_state_tariff_and_tax"
    group = vc.enum(vc.module(state, package).IsdRelationshipGroup, case.relationship_group)
    base, wealth = vc.money(case.amount_cents), vc.money(case.preexisting_wealth_cents)
    zero, no = vc.money(0), vc.boolean(False)
    disability = vc.enum(vc.module("Fiscal_types", package).DisabilityLevel, case.taxpayer_disability_level)
    if case.region == "galicia":
        out = vc.run(
            "Galicia_isd_inheritance_liquidation", "GaliciaIsdInheritanceLiquidation", package,
            taxable_base=base, relationship_group=group, completed_age=vc.integer(case.completed_age),
            taxpayer_disability_level=disability, preexisting_wealth=wealth, life_insurance_reduction=zero,
            other_compatible_reductions=zero, previous_relationship_reduction=zero,
            previous_disability_reduction=zero, accumulated_previous_taxable_bases=zero,
        )
        return dict(reduced_taxable_base_cents=int(out.reduced_taxable_base), gross_tax_cents=int(out.gross_tax),
                    deduction_cents=int(out.group_i_deduction), tax_due_cents=int(out.net_tax))
    if case.region == "andalucia":
        reduced = vc.run(
            "Isd_andalucia_inheritance_personal", "IsdAndaluciaInheritanceBase", package,
            taxable_base=base, relationship_group=group, taxpayer_disability_level=disability,
            habitual_home_reduction=zero, life_insurance_reduction=zero, other_compatible_reductions=zero,
        ).reduced_taxable_base
        scale = vc.run("Isd_andalucia_tariff", "IsdAndaluciaInheritanceScale", package,
                       reduced_taxable_base=reduced, accumulated_previous_taxable_bases=zero)
        tariff = vc.run("Isd_andalucia_tariff", "IsdAndaluciaInheritanceTariff", package,
                        reduced_taxable_base=reduced, theoretical_taxable_base=scale.theoretical_taxable_base,
                        gross_tax=scale.gross_tax, relationship_group=group)
        bonus = vc.run("Isd_andalucia_inheritance_bonus", "IsdAndaluciaInheritanceBonus", package,
                       current_tax_exact=tariff.current_tax_exact, relationship_group=group, state_deductions=zero)
        return dict(reduced_taxable_base_cents=int(reduced), gross_tax_cents=int(scale.gross_tax),
                    bonification_cents=int(bonus.regional_bonus_amount), tax_due_cents=int(bonus.net_tax))
    if case.region == "madrid":
        reduced = vc.money(case.reduced_taxable_base_cents)
        module = "Isd_madrid_tariff_and_coefficient"
        tariff = vc.run(module, "IsdMadridTariff", package, taxable_base=reduced)
        mult = vc.run(module, "IsdMadridMultiplierCoefficient", package, gross_tax=tariff.gross_tax,
                      relationship_group=group, preexisting_wealth=wealth)
        return dict(reduced_taxable_base_cents=int(reduced), gross_tax_cents=int(tariff.gross_tax),
                    tax_before_bonification_cents=int(mult.tax_liability), tax_due_cents=None)

    reduced = vc.run(
        "Isd_inheritance_reductions", "IsdInheritanceReductions", package, taxable_base=base,
        relationship_group=group, completed_age=vc.integer(case.completed_age),
        taxpayer_disability_level=disability, eligible_life_insurance=zero, exceptional_life_insurance=zero,
        transitional_insurance_relief_applies=no, habitual_home_value=zero, home_direct_relative_or_spouse=no,
        collateral_relative=no, cohabitation_years=vc.integer(0), home_retention_met=no,
        exempt_business_value=zero, business_relative_eligible=no, business_retention_met=no,
    ).taxable_base_after_state_reductions
    tariff = vc.run(state, "IsdStateTariff", package, taxable_base=reduced, regional_scale_approved=no,
                    regional_regulation_applicable=no, real_obligation_to_contribute=no,
                    real_estate_located_abroad=no, taxpayer_or_donor_not_resident=no)
    mult = vc.run(state, "IsdMultiplierCoefficient", package, relationship_group=group,
                  preexisting_wealth=wealth, regional_coefficients_approved=no,
                  regional_regulation_applicable=no, gross_tax=tariff.gross_tax)
    return dict(reduced_taxable_base_cents=int(reduced), gross_tax_cents=int(tariff.gross_tax),
                tax_due_cents=int(mult.tax_liability))


def _fields(fields):
    return {f.name: f.type for f in fields}


def _signatures(module, source: str) -> list[CatalogScopeSchema]:
    scopes = {
        s.name: CatalogScopeSchema(scope=s.name, inputs=_fields(s.inputs), outputs=_fields(s.outputs))
        for s in module.scopes
    }
    # El índice agrupa los subscopes públicos e internos. Solo los primeros son salidas.
    if re.search(r"^\s*output\s+\w+\s+scope\s", source, re.MULTILINE):
        for block in symbols.declaration_blocks(source):
            current = None
            for line in map(str.strip, block.splitlines()):
                if decl := symbols.DECL_RE.match(line):
                    current = scopes.get(decl[2])
                elif current and line.startswith("output ") and (sub := symbols.SUBSCOPE_RE.match(line)):
                    current.outputs[sub[1]] = sub[2]
    return list(scopes.values())


@lru_cache(maxsize=1)
def _catalog() -> dict[tuple[str, str], CatalogModuleDetail]:
    """Instantánea del checkout al arrancar, independiente de la presencia de _target."""
    root = vc.REPO_ROOT
    targets = tomllib.loads((root / "clerk.toml").read_text(encoding="utf-8"))["target"]
    entries = export.coverage.load()
    paths = vc.module_index()
    catalog = {}
    for target in targets:
        package = target["name"]
        for name in target["modules"]:
            path = paths[name]
            module = symbols.parse_module(path, root)
            source = path.read_bytes()
            catalog[package, name] = CatalogModuleDetail(
                package=package, module=name, path=module.path, uses=module.uses,
                scopes=_signatures(module, source.decode("utf-8")),
                coverage_state=entries[module.path].state, sha256=hashlib.sha256(source).hexdigest(),
                structures={s.name: _fields(s.data) for s in module.structures},
                enumerations={e.name: {v.name: v.payload for v in e.variants} for e in module.enumerations},
            )
    return catalog


@router.get("/catalogo/modulos", response_model=list[CatalogModuleSummary])
def modulos(
    package: str | None = Query(None, description="Target de clerk.toml."),
    estado: str | None = Query(None, description="Estado en docs/COVERAGE.md."),
    q: str = Query("", description="Subcadena del nombre de módulo o de scope, sin distinguir mayúsculas."),
):
    """Una firma por registro de paquete y módulo, incluidos los módulos comunes."""
    query = q.casefold()
    return [
        item for item in _catalog().values()
        if (package is None or package == item.package)
        and (estado is None or estado == item.coverage_state)
        and (query in item.module.casefold() or any(query in s.scope.casefold() for s in item.scopes))
    ]


@router.get("/catalogo/modulos/{package}/{module}", response_model=CatalogModuleDetail)
def detalle_modulo(package: str, module: str):
    """Devuelve las declaraciones y la trazabilidad de un módulo registrado."""
    item = _catalog().get((package, module))
    if item is None:
        raise HTTPException(404, "Paquete o módulo no registrado")
    return item


def _number(value) -> Fraction:
    # Evita exponentes arbitrarios y el redondeo binario al construir el racional.
    if type(value) in (float, int):
        return Fraction(str(value))
    if isinstance(value, str) and len(value) <= 128 and re.fullmatch(r"-?[0-9]+(?:\.[0-9]+|/[0-9]+)?", value):
        return Fraction(value)
    raise ValueError("Se requiere un decimal o una fracción exacta")


def _cents(value) -> int:
    if isinstance(value, dict) and value.keys() == {"euros"}:
        cents = _number(value["euros"]) * 100
        if cents.denominator == 1:
            return int(cents)
    if isinstance(value, dict) and value.keys() == {"cents"}:
        value = value["cents"]
    if type(value) is int:
        return value
    raise ValueError("Se requieren céntimos enteros o euros explícitos sin fracciones de céntimo")


def _convert(rt, kind, value):
    """Los tipos proceden solo de la clase generada del scope autorizado."""
    if kind is rt.Money:
        return rt.Money(_cents(value))
    if kind is rt.Decimal:
        return rt.Decimal(_number(value))
    if kind is rt.Integer and type(value) is int:
        return rt.Integer(value)
    if kind is rt.Bool and type(value) is bool:
        return rt.Bool(value)
    if kind is rt.Date and isinstance(value, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        day = date.fromisoformat(value)
        return rt.Date((day.year, day.month, day.day))
    if kind is rt.Duration and isinstance(value, dict):
        parts = ("years", "months", "days")
        if value.keys() == set(parts) and all(type(value[k]) is int for k in parts):
            return rt.Duration(tuple(value[k] for k in parts))
    if get_origin(kind) is rt.Option:
        return rt.Option(None if value is None else _convert(rt, get_args(kind)[0], value))
    if get_origin(kind) is rt.Array and isinstance(value, list):
        return rt.Array([_convert(rt, get_args(kind)[0], item) for item in value])
    if isinstance(kind, type) and issubclass(kind, rt.CatalaStruct) and isinstance(value, dict):
        if set(kind.fields.values()) == value.keys():
            return kind(**{k: _convert(rt, kind.__annotations__[k], value[label])
                           for k, label in kind.fields.items()})
    if isinstance(kind, type) and issubclass(kind, rt.CatalaEnum):
        return _enum(rt, kind, value)
    raise ValueError(f"Valor incompatible con {kind.__name__}")


def _enum(rt, kind, value):
    label = value if isinstance(value, str) else None
    if isinstance(value, dict) and len(value) == 1:
        label = next(iter(value))
    module = kind.__module__.split(".")[-1]
    # El backend copia los tipos de dependencias en cada paquete, conservando el módulo de origen.
    origin = next(m for m in _catalog().values() if m.module == module)
    variants = origin.enumerations[kind.name]
    member = next((code for code in kind.Code if code.label == label), None)
    if member is not None and label in variants:
        payload = variants[label]
        if payload is None and isinstance(value, str):
            return kind(member, rt.Unit())
        if payload and isinstance(value, dict):
            nested = getattr(sys.modules[kind.__module__], payload)
            return kind(member, _convert(rt, nested, value[label]))
    raise ValueError(f"Variante o contenido inválido para {kind.name}")


def _output(rt, value):
    if isinstance(value, rt.CatalaStruct):
        return {label: _output(rt, getattr(value, k)) for k, label in value.fields.items()}
    if isinstance(value, rt.CatalaEnum):
        label = value.code.label
        return label if isinstance(value.payload, rt.Unit) else {label: _output(rt, value.payload)}
    if isinstance(value, rt.Option):
        return None if value.value is None else _output(rt, value.value)
    if isinstance(value, rt.Array):
        return [_output(rt, item) for item in value]
    if isinstance(value, (rt.Integer, rt.Money)):
        return int(value)
    return json.loads(value.to_json())


def _input_class(generated, scope):
    # Catala 1.3.2 separa todas las mayúsculas (YLeon, DT9) y quita el guion de
    # «_2025» en las clases. Añadir alias idempotentes permite usar siempre vc.run.
    namespace = vars(generated)
    cls = namespace[scope.replace("_", "") + "In"]
    namespace.setdefault(scope + "In", cls)
    function = re.sub(r"(?<!^)(?=[A-Z])", "_", scope).lower()
    namespace.setdefault(vc._snake(scope), namespace[function])
    return cls


_private_run = ContextVar("catalog_private_run", default=False)


def _diagnostic(*args, **kwargs):
    if not _private_run.get():
        print(*args, **kwargs)


@lru_cache(maxsize=None)
def _protect_inputs(generated):
    # Las aserciones de Catala 1.3.2 imprimen operandos antes de lanzar CatalaError.
    # Limitar el filtro al código generado y a esta petición, sin redirigir sys.stdout.
    namespace = vars(generated)
    namespace.setdefault("print", _diagnostic)
    for dependency in tuple(namespace.values()):
        if isinstance(dependency, ModuleType) and dependency.__package__ == generated.__package__:
            _protect_inputs(dependency)


@router.post("/catalogo/ejecutar", response_model=CatalogExecuteResponse)
def ejecutar(request: CatalogExecuteRequest):
    """Ejecuta una firma registrada con entradas completas y tipos estrictos."""
    item = detalle_modulo(request.package, request.module)
    signature = next((s for s in item.scopes if s.scope == request.scope), None)
    if signature is None:
        raise HTTPException(404, "Scope no declarado en el módulo")
    if signature.inputs.keys() != request.inputs.keys():
        raise HTTPException(422, {"missing": sorted(signature.inputs.keys() - request.inputs.keys()),
                                  "unknown": sorted(request.inputs.keys() - signature.inputs.keys())})
    with _backend(item.package) as rt:
        generated = vc.module(item.module, item.package)
        cls = _input_class(generated, signature.scope)
        inputs = {}
        for name in signature.inputs:
            try:
                inputs[name] = _convert(rt, cls.__annotations__[name + "_in"], request.inputs[name])
            except (ValueError, ArithmeticError) as exc:
                raise HTTPException(422, f"{name}: {exc}") from exc
        _protect_inputs(generated)
        token = _private_run.set(True)
        try:
            result = vc.run(item.module, signature.scope, item.package, **inputs)
        finally:
            _private_run.reset(token)
        return CatalogExecuteResponse(package=item.package, module=item.module, scope=signature.scope,
                                      outputs=_output(rt, result), sha256=item.sha256,
                                      coverage_state=item.coverage_state)
