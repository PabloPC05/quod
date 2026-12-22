"""Safe Catala literate-Markdown packaging for consolidated BOE articles.

Fixes the editorial-note packaging defect documented in `prototype/luna-ir`
(`36fcaa26`) and `A20-20261222-01`:

In consolidated BOE Markdown from `legalize-es`, editorial notes appear as
Markdown blockquotes starting with `>` at column 0 (e.g. `> <small>Se modifica...
</small>` or `> Téngase en cuenta...`). Catala 1.3.2 parses any line starting
with `>` outside fenced code blocks as a Catala literate directive (`> Module`,
`> Using`, `> Include`), causing syntax errors before candidate code is even
typechecked.

This module isolates editorial notes and stray fenced delimiters when assembling
a `.catala_en.md` compilation unit while:
  1. Preserving the verbatim source text untouched (with its original SHA-256)
     for line-number provenance anchoring.
  2. Preserving a strict 1:1 line-number correspondence between source lines and
     packaged prose lines so Catala error diagnostics map cleanly back to the
     original article.
  3. Rejecting any candidate code block that attempts to inject unauthorized
     Catala directives (`> Module`, `> Using`, `> Include`, `#[...]`, or extra
     `declaration scope`).
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from typing import Any

CATALA_DIRECTIVE_RE = re.compile(r"^[ \t]*>")
FENCE_RE = re.compile(r"^[ \t]*(```|~~~)")
CANDIDATE_BLOCKS_RE = re.compile(
    r"\s*```catala-metadata\n(?P<meta>[^`]*)```\s*```catala\n(?P<body>[^`]*)```\s*",
    re.DOTALL,
)
FORBIDDEN_CANDIDATE_DIRECTIVE_RE = re.compile(
    r"(?m)^[ \t]*(?:>|#\[|declaration[ \t]+scope[ \t]+(?!ProgressiveScale\b|ApplicableRate\b))"
)


@dataclass(frozen=True)
class PackagedArticle:
    """Result of safely packaging a verbatim BOE article with Catala code."""

    source_sha256: str
    packaged_text: str
    sanitized_lines: list[int]
    editorial_lines: list[int]
    line_count_source: int

    def to_metadata(self) -> dict[str, Any]:
        return {
            "source_sha256": self.source_sha256,
            "sanitized_lines": self.sanitized_lines,
            "editorial_lines": self.editorial_lines,
            "line_count_source": self.line_count_source,
        }


def sanitize_prose_for_catala(verbatim_article: str) -> tuple[str, list[int], list[int]]:
    """Transform verbatim BOE Markdown so Catala never misreads prose as directives.

    - Preserves exact line count (1:1 line mapping with `verbatim_article`).
    - Any line starting with `>` (editorial note or blockquote) is prefixed with
      four spaces and stripped of the leading `>` marker (`    [editorial] ...`),
      preventing Catala from parsing it as a directive while keeping it readable.
    - Any stray code fence delimiter (``` or ~~~) in source prose is escaped to
      indented prose so it cannot prematurely open/close a `catala` code block.
    """
    out_lines: list[str] = []
    sanitized_lines: list[int] = []
    editorial_lines: list[int] = []

    for idx, line in enumerate(verbatim_article.splitlines(), start=1):
        if CATALA_DIRECTIVE_RE.match(line):
            stripped = line.lstrip(" \t")
            rest = stripped[1:].lstrip(" ")
            out_lines.append(f"    [editorial-note] {rest}" if rest else "    [editorial-note]")
            sanitized_lines.append(idx)
            editorial_lines.append(idx)
        elif FENCE_RE.match(line):
            out_lines.append("    [escaped-fence] " + line.lstrip(" \t").replace("`", "'").replace("~", "-"))
            sanitized_lines.append(idx)
        else:
            out_lines.append(line)

    return "\n".join(out_lines), sanitized_lines, editorial_lines


def validate_direct_candidate_blocks(candidate_code: str, allowed_scopes: tuple[str, ...] = ("ProgressiveScale", "ApplicableRate")) -> None:
    """Validate that direct LLM Catala output has exactly two fenced blocks and no rogue directives."""
    if not CANDIDATE_BLOCKS_RE.fullmatch(candidate_code):
        raise ValueError("expected exactly two Catala blocks: ```catala-metadata and ```catala")
    scope_alt = "|".join(re.escape(s) for s in allowed_scopes)
    forbidden = re.compile(rf"(?m)^[ \t]*(?:>|#\[|declaration[ \t]+scope[ \t]+(?!({scope_alt})\b))")
    if forbidden.search(candidate_code):
        raise ValueError("unexpected Catala directive or unauthorized scope declaration in candidate")


def package_catala_article(verbatim_article: str, catala_code: str, *, validate_blocks: bool = False) -> PackagedArticle:
    """Assemble a compilable `.catala_en.md` from verbatim BOE text and Catala blocks."""
    if validate_blocks:
        validate_direct_candidate_blocks(catala_code)

    source_sha = hashlib.sha256(verbatim_article.encode("utf-8")).hexdigest()
    safe_prose, sanitized_lines, editorial_lines = sanitize_prose_for_catala(verbatim_article)

    # Guarantee post-condition: zero lines in safe_prose start with '>' or fence markers.
    for line_no, line in enumerate(safe_prose.splitlines(), start=1):
        if CATALA_DIRECTIVE_RE.match(line):
            raise AssertionError(f"Postcondition violated: directive-like '>' remains at line {line_no}")
        if FENCE_RE.match(line):
            raise AssertionError(f"Postcondition violated: code fence remains at line {line_no}")

    packaged = safe_prose + "\n\n" + catala_code.strip() + "\n"
    return PackagedArticle(
        source_sha256=source_sha,
        packaged_text=packaged,
        sanitized_lines=sanitized_lines,
        editorial_lines=editorial_lines,
        line_count_source=len(verbatim_article.splitlines()),
    )
