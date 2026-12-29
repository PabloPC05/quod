/** Reprocesa las respuestas de la AEAT con el cliente real. No abre conexiones. */
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { test } from 'node:test';
import { gunzipSync } from 'node:zlib';
import { ZkSession, findDatosResumenHtml, parseDatosResumenHtml } from '../../../tools/renta-open-cli/zk_client.ts';

const read = (file: string) => readFileSync(new URL(file, import.meta.url));
const manifest = JSON.parse(read('MANIFEST.json').toString());

for (const item of manifest.cases) {
  test(item.case_id, async () => {
    const trace = JSON.parse(gunzipSync(read(item.trace_file)).toString());
    const expected = JSON.parse(read(item.response_file).toString());
    let index = 0;
    const session = new ZkSession({
      minDelayMs: 0, // Exclusivamente para la lectura local de la traza ya capturada.
      fetchImpl: async (url, options) => {
        const row = trace.requests[index++];
        assert.equal(url, row.url);
        assert.equal(options?.method, row.method);
        assert.equal(options?.body, row.request_body);
        return new Response(row.response_body, { status: row.status });
      },
    });
    await session.open(manifest.endpoint_url);
    for (const row of trace.requests.slice(1)) {
      const body = new URLSearchParams(row.request_body);
      const events = [];
      for (let i = 0; body.has(`cmd_${i}`); i++) {
        events.push({
          cmd: body.get(`cmd_${i}`)!,
          uuid: body.get(`uuid_${i}`)!,
          data: JSON.parse(body.get(`data_${i}`)!),
        });
      }
      await session.sendEvents(events);
    }
    assert.equal(index, item.request_count);
    const html = findDatosResumenHtml(session.widgets);
    assert.ok(html);
    assert.deepEqual(parseDatosResumenHtml(html), { resumen: expected.resumen, casillas: expected.casillas });
  });
}
