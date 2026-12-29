"""Justificantes tabulares específicos de la ruta individual de 2025.

Solo se reconocen cabeceras explícitas. Una venta genérica no acredita cotización,
ni un alquiler genérico acredita el uso comercial durante el año completo.
"""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass
from datetime import date
from typing import ClassVar, Sequence

from .amounts import parse_date
from .schema import PensionPlanEventRecord, Record, SchemaError, SourceProvenance, _f


@dataclass(frozen=True, kw_only=True)
class ListedShareRecord(Record):
    KIND: ClassVar[str] = "listed_share"
    PRIMARY: ClassVar[str] = "listed_share_sale_cents"
    listed_share_sale_cents: int = _f("money")
    listed_share_cost_cents: int = _f("money")
    issuer: str = _f("str", default="")


@dataclass(frozen=True, kw_only=True)
class DonationRecord(Record):
    KIND: ClassVar[str] = "donations_to_foundations"
    PRIMARY: ClassVar[str] = "donations_to_foundations_cents"
    donations_to_foundations_cents: int = _f("money")


@dataclass(frozen=True, kw_only=True)
class CommercialRentRecord(Record):
    KIND: ClassVar[str] = "commercial_rent"
    PRIMARY: ClassVar[str] = "commercial_rent_cents"
    commercial_rent_cents: int = _f("money")


@dataclass(frozen=True, kw_only=True)
class SoleMinorRecord(Record):
    KIND: ClassVar[str] = "sole_minor"
    PRIMARY: ClassVar[str] = "sole_minor_birth_date"
    sole_minor_birth_date: str = _f("date")


# No se amplía el esquema de extracción semántica de otros ejercicios.
COLUMNS = {
    "pension_contribution_cents": "aportacion plan de pensiones individual",
    "listed_share_sale_cents": "venta de acciones cotizadas",
    "listed_share_cost_cents": "coste de acciones cotizadas",
    "donations_to_foundations_cents": "donativos a fundaciones fuera de ley 49/2002",
    "commercial_rent_cents": "alquiler comercial anual sin gastos",
    "sole_minor_birth_date": "nacimiento hijo menor unico",
    "listed_share_issuer": "entidad emisora",
}
AMOUNTS = ("pension_contribution_cents", ListedShareRecord.PRIMARY, DonationRecord.PRIMARY,
           CommercialRentRecord.PRIMARY)
_ALIASES = {label: key for key, label in COLUMNS.items()}


def profile_header(row: Sequence[str]) -> tuple[dict[str, int], bool] | None:
    labels = [unicodedata.normalize("NFKD", cell).encode("ascii", "ignore").decode().lower() for cell in row]
    keys = [_ALIASES.get(label, label) for label in labels]
    if not set(keys).intersection(COLUMNS):
        return None
    fields = set(keys)
    if fields.intersection({"listed_share_sale_cents", "listed_share_cost_cents"}):
        required = {"listed_share_sale_cents", "listed_share_cost_cents"}
        if not required <= fields or fields - required - {"listed_share_issuer", "titular"}:
            raise SchemaError("Venta cotizada sin valor de transmisión o adquisición.")
    elif len(fields - {"titular"}) != 1 or not fields.intersection((*AMOUNTS, SoleMinorRecord.PRIMARY)):
        raise SchemaError("Una clase de partida por tabla.")
    units = {key == label for key, label in zip(keys, labels) if key.endswith("_cents")}
    if len(units) > 1:
        raise SchemaError("Unidades monetarias mezcladas.")
    if len(fields) != len(keys):
        raise SchemaError("Columnas duplicadas.")
    return {key: i for i, key in enumerate(keys)}, True in units


def profile_record(values: dict[str, str], ref: SourceProvenance) -> Record:
    def amount(key: str) -> int:
        value = ref.cell_cents(values[key])
        if value is None or value < 0:
            raise SchemaError("Importe no válido.")
        return value

    if "pension_contribution_cents" in values:
        return PensionPlanEventRecord(provenance=ref, event_kind="individual_contribution",
                                      amount_cents=amount("pension_contribution_cents"))
    if ListedShareRecord.PRIMARY in values:
        return ListedShareRecord(provenance=ref, listed_share_sale_cents=amount(ListedShareRecord.PRIMARY),
                                 listed_share_cost_cents=amount("listed_share_cost_cents"),
                                 issuer=values.get("listed_share_issuer", ""))
    if DonationRecord.PRIMARY in values:
        return DonationRecord(provenance=ref, donations_to_foundations_cents=amount(DonationRecord.PRIMARY))
    if CommercialRentRecord.PRIMARY in values:
        return CommercialRentRecord(provenance=ref, commercial_rent_cents=amount(CommercialRentRecord.PRIMARY))
    birth = parse_date(values[SoleMinorRecord.PRIMARY])
    if not birth or len(values[SoleMinorRecord.PRIMARY]) > 10:
        raise SchemaError("Fecha de nacimiento no válida.")
    return SoleMinorRecord(provenance=ref, sole_minor_birth_date=birth)


def check_profiles(records, region: str) -> None:
    for cls in (ListedShareRecord, CommercialRentRecord, SoleMinorRecord):
        if sum(isinstance(row, cls) for row in records) > 1:
            raise ValueError("Solo se admite una venta cotizada, un alquiler y un menor por expediente.")
    for row in records:
        if isinstance(row, SoleMinorRecord):
            if region != "MD" or not "2008-01-01" <= row.sole_minor_birth_date <= "2025-12-31":
                raise ValueError("El hijo debe ser menor a 31/12/2025 y el declarante residente en Madrid.")
        if isinstance(row, ListedShareRecord) and row.listed_share_sale_cents < row.listed_share_cost_cents:
            raise ValueError("Solo se admiten ganancias de acciones cotizadas sin recompra.")


def profile_facts(dossier) -> dict:
    facts = {
        "donations_to_foundations_cents": sum(
            r.donations_to_foundations_cents for r in dossier.of_type(DonationRecord)
        ),
    }
    for row in dossier.of_type(CommercialRentRecord):
        facts["commercial_rent_cents"] = row.commercial_rent_cents
    for row in dossier.of_type(ListedShareRecord):
        facts.update(listed_share_sale_cents=row.listed_share_sale_cents,
                     listed_share_cost_cents=row.listed_share_cost_cents, listed_share_issuer=row.issuer)
    for row in dossier.of_type(SoleMinorRecord):
        facts["sole_minor_birth_date"] = date.fromisoformat(row.sole_minor_birth_date)
    return facts
