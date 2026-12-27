"""Pruebas sintéticas de Chat Completions, troceado y OCR. Sin servicios externos."""

from __future__ import annotations

import base64
import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from unittest.mock import Mock, patch
from urllib.error import HTTPError

import pytest

from ingest import (
    EXTRACTION_JSON_SCHEMA, Attachment, OpenAICompatibleBackend, apply_ocr, extract_semantic, ingest_documents,
    make_tesseract_ocr, normalize, ollama_backend, verify,
)

NIF, IBAN = "00000000T", "ES0000000000000000000000"


@pytest.fixture
def endpoint():
    requests, replies = [], []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            raw = self.rfile.read(int(self.headers["Content-Length"]))
            requests.append((self.path, self.headers, json.loads(raw)))
            status, content = replies.pop(0)
            if status == 200:
                content = json.dumps({"choices": [{"message": {"content": content}}]})
            self.send_response(status)
            self.end_headers()
            self.wfile.write(content.encode())

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01})
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}", requests, replies
        finally:
            server.shutdown()
            thread.join()


def pdf(*lines):
    fitz = pytest.importorskip("pymupdf")
    with fitz.open() as document:
        for index, line in enumerate(lines):
            page = document.new_page(width=360, height=100 + index * 10)
            if line:
                page.insert_text((10, 30), line, fontsize=8)
        return normalize(("documento.pdf", document.tobytes()))


def test_http_prompt_is_redacted_and_fenced_json_restored(endpoint):
    host, requests, replies = endpoint
    backend = OpenAICompatibleBackend("modelo", host + "/v1/", api_key="prueba", extra_headers={"X-Test": "ok"})
    line = f"Cuenta {IBAN} NIF {NIF} intereses 23,10 retención 4,39"
    masked = "Cuenta [IBAN_1] NIF [NIF_1] intereses 23,10 retención 4,39"
    answer = {"records": [{"kind": "interest_income", "gross_cents": 2310, "withholding_cents": 439, "page": 1,
                           "raw_quote": masked, "account_ref": "[IBAN_1]"}]}
    replies.append((200, f"```json\n{json.dumps(answer)}\n```"))
    result = ingest_documents([("documento.txt", line.encode())], backend)
    [(path, headers, body)] = requests
    assert path == "/v1/chat/completions"
    assert headers["Authorization"] == "Bearer prueba" and headers["X-Test"] == "ok"
    assert headers["Content-Type"] == "application/json"
    assert body["model"] == "modelo" and body["temperature"] == 0
    assert body["response_format"] == {
        "type": "json_schema",
        "json_schema": {"name": "fiscal_extraction", "strict": True, "schema": EXTRACTION_JSON_SCHEMA},
    }
    assert IBAN not in json.dumps(body) and NIF not in json.dumps(body)
    assert masked in body["messages"][0]["content"]
    assert not result.issues and result.records[0].account_ref == IBAN
    assert result.records[0].provenance.raw_quote == line


@pytest.mark.parametrize("status", [400, 422])
def test_ollama_schema_fallback(endpoint, status):
    host, requests, replies = endpoint
    replies.extend([(status, "unsupported response_format: json_schema"), (200, '{"records":[]}')])
    backend = ollama_backend(host=host + "/")
    assert backend.extract("JSON", EXTRACTION_JSON_SCHEMA) == {"records": []}
    first, second = requests
    assert first[0] == second[0] == "/v1/chat/completions"
    assert "Authorization" not in first[1]
    assert first[2]["model"] == "qwen2.5:3b"
    assert first[2]["response_format"]["type"] == "json_schema"
    assert second[2] == {**first[2], "response_format": {"type": "json_object"}}


@pytest.mark.parametrize("schema,status,detail,calls", [
    (True, 400, "unknown model", 1),
    (True, 401, "json_schema", 1),
    (True, 422, "json_schema unsupported", 2),
    (False, 400, "response_format unsupported", 1),
])
def test_http_errors_do_not_retry_indefinitely(endpoint, schema, status, detail, calls):
    host, requests, replies = endpoint
    replies.extend([(status, detail)] * calls)
    with pytest.raises(HTTPError) as error:
        ollama_backend(host=host, use_json_schema=schema).extract("JSON", EXTRACTION_JSON_SCHEMA)
    assert error.value.code == status and len(requests) == calls
    assert requests[-1][2]["response_format"]["type"] == ("json_schema" if schema and calls == 1 else "json_object")


def test_only_authorized_scanned_page_is_rendered(endpoint):
    host, requests, replies = endpoint
    backend = ollama_backend(host=host)
    document = pdf(f"NIF {NIF}", "")
    replies.extend([(200, '{"records":[]}')] * 2)
    blocked = extract_semantic(document, backend)
    assert [issue.code for issue in blocked.issues] == ["ocr_requires_consent"]
    assert isinstance(requests[0][2]["messages"][0]["content"], str)
    allowed = extract_semantic(document, backend, allow_unredacted_images=True)
    assert not allowed.issues
    text, image = requests[1][2]["messages"][0]["content"]
    assert text["type"] == "text" and "páginas [2]" in text["text"] and NIF not in text["text"]
    assert image["type"] == "image_url"
    prefix, data = image["image_url"]["url"].split(",")
    assert prefix == "data:image/png;base64"
    fitz = pytest.importorskip("pymupdf")
    with fitz.open(stream=document.raw_bytes) as original:
        assert base64.b64decode(data, validate=True) == original[1].get_pixmap(dpi=150).tobytes("png")


def test_png_attachments_are_encoded_once(endpoint):
    host, requests, replies = endpoint
    fitz = pytest.importorskip("pymupdf")
    with fitz.open() as document:
        png = document.new_page(width=10, height=10).get_pixmap().tobytes("png")
    encoded = base64.b64encode(png)
    attachments = [Attachment("image/png", data, (1,)) for data in (png, encoded)]
    replies.append((200, '{"records":[]}'))
    ollama_backend(host=host).extract("JSON", EXTRACTION_JSON_SCHEMA, attachments)
    _, first, second = requests[0][2]["messages"][0]["content"]
    assert first == second == {"type": "image_url", "image_url": {"url": "data:image/png;base64," + encoded.decode()}}


def test_six_pages_share_placeholders_and_all_quotes_pass_firewall():
    identifiers = [NIF, "00000001R", "00000001R", NIF, NIF, "00000001R"]
    taxes = ["0,19", "0,38", "0,57", "0,76", "0,95", "1,14"]
    lines = [f"Cuenta {IBAN} NIF {nif} intereses {i},00 retención {taxes[i - 1]}"
             for i, nif in enumerate(identifiers, 1)]
    document = pdf(*lines)
    seen = []

    def extract(prompt, schema, attachments):
        pages = re.findall(r'<page number="(\d+)">\n(.*?)\n</page>', prompt, re.S)
        seen.append(pages)
        return {"records": [
            {"kind": "interest_income", "gross_cents": int(n) * 100, "withholding_cents": int(n) * 19,
             "page": int(n), "raw_quote": quote}
            for n, quote in pages
        ]}

    backend = Mock(is_local=False)
    backend.extract.side_effect = extract
    limit = 2 * len("Cuenta [IBAN_1] NIF [NIF_1] intereses 1,00 retención 0,19")
    result = extract_semantic(document, backend, max_chars_per_chunk=limit)
    assert [len(chunk) for chunk in seen] == [2, 2, 2]
    masked = [quote for chunk in seen for _, quote in chunk]
    assert masked == [f"Cuenta [IBAN_1] NIF [NIF_{token}] intereses {i},00 retención {taxes[i - 1]}"
                      for i, token in enumerate([1, 2, 2, 1, 1, 2], 1)]
    checked = verify([document], [result])
    assert not checked.rejected_records and not checked.held_records and not checked.issues
    assert [r.provenance.page for r in checked.records] == list(range(1, 7))
    assert [r.provenance.raw_quote for r in checked.records] == lines


def test_oversized_pages_remain_whole_and_errors_are_isolated():
    document = pdf("Intereses 1,00", "Intereses 2,00", "Intereses 3,00")
    backend = Mock(is_local=False)
    backend.extract.side_effect = [
        {"records": [{"kind": "interest_income", "gross_cents": 100, "page": 1}]},
        TimeoutError("detalle privado"),
        {"records": [None, {"kind": "interest_income", "gross_cents": 300, "page": 3}]},
    ]
    result = extract_semantic(document, backend, max_chars_per_chunk=1)
    assert [record.provenance.page for record in result.records] == [1, 3]
    assert [issue.code for issue in result.issues] == ["backend_error", "invalid_record"]
    assert result.issues[0].page == 2 and result.issues[0].message == "TimeoutError"
    for page, call in zip(document.pages, backend.extract.call_args_list, strict=True):
        assert page.text in call.args[0]
    with pytest.raises(ValueError, match="max_chars_per_chunk"):
        extract_semantic(document, backend, max_chars_per_chunk=0)


def test_tesseract_reads_requested_page_via_stdin():
    document = pdf("Texto original", "")
    with patch("ingest.backends.shutil.which", return_value="/bin/tesseract"), \
            patch("ingest.backends.subprocess.run") as run:
        run.return_value.stdout = "Retención 2,50\n".encode()
        checked = apply_ocr(document, make_tesseract_ocr(lang="spa+eng", dpi=144))
    assert checked.pages[0] == document.pages[0]
    assert checked.pages[1].text == "Retención 2,50" and not checked.pages[1].has_text_layer
    fitz = pytest.importorskip("pymupdf")
    with fitz.open(stream=document.raw_bytes) as original:
        expected = original[1].get_pixmap(dpi=144).tobytes("png")
    run.assert_called_once_with(["/bin/tesseract", "stdin", "stdout", "-l", "spa+eng"],
                                input=expected, capture_output=True, check=True)


def test_ocr_missing_dependencies():
    with patch.dict("sys.modules", {"pymupdf": None}), pytest.raises(RuntimeError, match="PyMuPDF"):
        make_tesseract_ocr()
    with patch("ingest.backends._pymupdf"), patch("ingest.backends.shutil.which", return_value=None):
        with pytest.raises(RuntimeError, match="tesseract"):
            make_tesseract_ocr()
