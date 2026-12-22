"""Prioriza lecturas del Planner. Ninguna señal autoriza una plantilla."""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_coverage import compute_coverage
from normative_impact import extract_source
from extract import regex


def classify(text):
    if re.search(r"Téngase en cuenta|con efectos|derogad[oa]|2027", text, re.I):
        return "vigencia"
    if re.search(r"salvo|excepto|no obstante|incompatible|alternativ", text, re.I):
        return "excepciones"
    if text.count("|") >= 8:
        return "tabla"
    figures = regex(text)
    if figures["porcentajes"] and figures["euros"]:
        return "porcentaje_e_importe"
    if figures["porcentajes"]:
        return "porcentaje"
    if figures["euros"]:
        return "importe"
    return "otra_lectura"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    inventory = {}
    report, errors = compute_coverage(Path.cwd(), inventory=inventory)
    if errors:
        raise ValueError(errors)
    linked = {(n["norm_id"], key) for n in report["inverse_index"].values()
              for key in n["precepts"]}
    cache, rows = {}, []
    for norm, block in inventory.items():
        for row in block["precepts"]:
            if (row["computability"] != "computable" or row["inherited_status"]
                    or row["module_ref"] or row["legacy_linked"] or (norm, row["precept_id"]) in linked):
                continue
            path = Path(row["source_path"])
            if path not in cache:
                x = extract_source(path)
                cache[path] = (path.read_text().splitlines(), x.sha256,
                               {p["line"]: p["end_line"] for p in x.precepts})
            lines, sha, ends = cache[path]
            start = row["source_line"]
            if not row["source_verified"] or row["derogated"] or sha != row["source_sha256"] or start not in ends:
                family = "revisar_fuente"
            else:
                family = classify("\n".join(lines[start-1:ends[start]]))
            rows.append(dict(norm=norm, article=row["precept_id"], family=family,
                             source=str(path), line=start))
    summary = report["summary"]
    result = dict(unindexed=summary["unindexed_primary_norms"], corpus=summary["precepts"],
                  screened=len(rows), by_family=Counter(r["family"] for r in rows))
    if args.rows:
        result["rows"] = rows
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
