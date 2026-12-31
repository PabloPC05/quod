import assert from 'node:assert/strict';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import {
  ZkError,
  ZkSession,
  computeCacheKey,
  extractTextNodes,
  findCasillaPopupButton,
  findDatosResumenHtml,
  findWidgets,
  formatSpanishNumber,
  inputChangeData,
  parseDatosResumenHtml,
  parseSpanishNumber,
  parseZkHtml,
  readDiskCache,
  summarizeWidgets,
  writeDiskCache,
} from './zk_client.ts';

const SAMPLE_HTML = `<html><head><title>Renta 2025</title></head><body><script>
zkmx(['zk.Desktop','root',{dt:'desktop-1',uu:'/wlpl/PARE-RW25/rwda/zkau',cu:'/wlpl/PARE-RW25',ru:'/OPEN/index.zul'}, {}, [
 ['zul.wgt.Label','header',{value:'Impuesto sobre la Renta de las Personas Físicas. - Modelo 100'}, {}, []],
 ['zul.wgt.Label','title',{value:'Datos Identificativos'}, {}, []],
 ['zul.wgt.Label','spanish',{value:'Castellano'}, {}, []],
 ['zul.inp.Textbox','nif',{id:'DF_NIF_D'}, {}, []],
 ['zul.inp.Textbox','spouse',{id:'DPNIF_C'}, {}, []],
 ['zul.inp.Textbox','child',{id:'NOMHMEN'}, {}, []],
 ['zul.wgt.Div','summary-container',{id:'summaryContainer'}, {}, []],
 ['zul.wgt.Button','accept',{id:'botonAceptar',label:'Aceptar'}, {}, []],
 ['zul.wgt.Button','upload',{id:'btUpload',upload:'true,maxsize=5000'}, {}, []],
 ['zul.wgt.Button','uploadcy',{id:'btUploadcy',upload:'true,maxsize=5000'}, {}, []]
]])</script></body></html>`;

test('parseZkHtml parses a self-contained ZK bootstrap fixture', () => {
  const page = parseZkHtml(SAMPLE_HTML);

  assert.equal(page.title, 'Renta 2025');
  assert.equal(page.dtid, 'desktop-1');
  assert.equal(page.zkauPath, '/wlpl/PARE-RW25/rwda/zkau');
  assert.equal(page.contextPath, '/wlpl/PARE-RW25');
  assert.equal(page.requestPath, '/OPEN/index.zul');
  assert.equal(page.rootUuid, 'root');
  assert.ok(page.widgets.length === 1);

  const summary = summarizeWidgets(page.widgets);
  assert.equal(summary.total, 11);

  const buttons = findWidgets(page.widgets, (w) => w.type === 'zul.wgt.Button');
  assert.ok(buttons.some((b) => b.props.id === 'botonAceptar' && b.props.label === 'Aceptar'));
  assert.ok(buttons.some((b) => b.props.id === 'btUpload' && String(b.props.upload).startsWith('true')));
  assert.ok(buttons.some((b) => b.props.id === 'btUploadcy' && String(b.props.upload).startsWith('true')));

  const textNodes = extractTextNodes(page.widgets);
  assert.ok(textNodes.some((n) => n.text.includes('Modelo 100')));
  assert.ok(textNodes.some((n) => n.text === 'Castellano'));
  assert.ok(textNodes.some((n) => n.text === 'Datos Identificativos'));

  const nifInput = findWidgets(page.widgets, (w) => w.props.id === 'DF_NIF_D');
  assert.equal(nifInput.length, 1);
  assert.equal(nifInput[0].type, 'zul.inp.Textbox');
  assert.equal(findWidgets(page.widgets, (w) => w.props.id === 'DPNIF_C').length, 1);
});

test('findCasillaPopupButton matches secondary casilla ids and labels without prefix collisions', () => {
  const widgets = parseZkHtml(`<html><script>zkmx(['zk.Desktop','root',{dt:'d',uu:'/zkau'}, {}, [
    ['zul.wgt.Button','interest',{id:'boton0027',label:'Intereses [0027]'}, {}, []],
    ['zul.wgt.Button','dividend',{id:'boton0029',label:'Dividendos [0029]'}, {}, []],
    ['zul.wgt.Button','withholding',{id:'boton0596',tooltiptext:'Retenciones casilla 0596'}, {}, []]
  ]])</script></html>`).widgets;

  assert.equal(findCasillaPopupButton(widgets, '27')?.uuid, 'interest');
  assert.equal(findCasillaPopupButton(widgets, '0029')?.uuid, 'dividend');
  assert.equal(findCasillaPopupButton(widgets, '596')?.uuid, 'withholding');
  assert.equal(findCasillaPopupButton(widgets, '0028'), undefined);
});

test('findCasillaPopupButton follows the RWO casilla label to its paired botonBxx editor', () => {
  const widgets = parseZkHtml(`<html><script>zkmx(['zk.Desktop','root',{dt:'d',uu:'/zkau'}, {}, [
    ['zk.Macro','interest-row',{id:'lvb11'}, {}, [
      ['zul.wgt.Label','casilla',{id:'idcasilla',value:'0027'}, {}, []],
      ['zul.inp.Textbox','summary',{id:'B11',readonly:true}, {}, []],
      ['zul.wgt.Button','edit',{id:'botonB11'}, {}, []]
    ]]
  ]])</script></html>`).widgets;

  assert.equal(findCasillaPopupButton(widgets, '0027')?.uuid, 'edit');
});

test('ZkSession persists cookies, form-encodes sendEvents, and applies rs updates', async () => {
  const calls: Array<{ url: string; method: string; headers: Headers; body?: string }> = [];

  const mockFetch: typeof fetch = async (input, init) => {
    const url = typeof input === 'string' ? input : input instanceof URL ? input.toString() : input.url;
    const method = init?.method ?? 'GET';
    const headers = new Headers(init?.headers);
    const body = typeof init?.body === 'string' ? init.body : undefined;
    calls.push({ url, method, headers, body });

    if (method === 'GET') {
      const resHeaders = new Headers({ 'content-type': 'text/html; charset=UTF-8' });
      resHeaders.append('set-cookie', 'JSESSIONID=abc123; Path=/wlpl/PARE-RW25; HttpOnly');
      resHeaders.append('set-cookie', 'AEAT_TOKEN=xyz789; Path=/');
      return new Response(SAMPLE_HTML, { status: 200, headers: resHeaders });
    }

    const resBody = JSON.stringify({
      rs: [
        ['setAttr', ['nif', 'value', '12345678Z']],
        [
          'addChd',
          [
            'root',
            "['zul.wgt.Label','wNew1',{id:'cas001',value:'1234,56'},{},[]]",
          ],
        ],
      ],
    });
    return new Response(resBody, {
      status: 200,
      headers: { 'content-type': 'application/json' },
    });
  };

  const session = new ZkSession({ minDelayMs: 0, fetchImpl: mockFetch });
  const entryUrl =
    'https://www2.agenciatributaria.gob.es/wlpl/PARE-RW25/OPEN/index.zul?TACCESO=COLAB&EJER=2025';
  const page = await session.open(entryUrl);
  assert.equal(page.dtid, 'desktop-1');

  const result = await session.sendEvents([
    { uuid: 'w39Pl6', cmd: 'onChange', data: { value: '12345678Z', start: 9 } },
    { uuid: 'w39Pyf', cmd: 'onClick', data: {} },
  ]);

  assert.equal(calls.length, 2);
  assert.equal(
    calls[1].url,
    'https://www2.agenciatributaria.gob.es/wlpl/PARE-RW25/rwda/zkau',
  );
  assert.equal(calls[1].headers.get('cookie'), 'JSESSIONID=abc123; AEAT_TOKEN=xyz789');

  const form = new URLSearchParams(calls[1].body);
  assert.equal(form.get('dtid'), 'desktop-1');
  assert.equal(form.get('cmd_0'), 'onChange');
  assert.equal(form.get('uuid_0'), 'w39Pl6');
  assert.equal(form.get('data_0'), JSON.stringify({ value: '12345678Z', start: 9 }));
  assert.equal(form.get('cmd_1'), 'onClick');
  assert.equal(form.get('uuid_1'), 'w39Pyf');

  assert.equal(result.rs.length, 2);
  assert.equal(session.widgetMap.get('nif')?.props.value, '12345678Z');
  assert.equal(session.widgetMap.get('wNew1')?.props.value, '1234,56');
  assert.equal(session.requestTrace.length, 2);
  assert.equal(session.requestTrace[0].method, 'GET');
  assert.equal(session.requestTrace[1].method, 'POST');
  assert.equal(session.requestTrace[1].status, 200);
  assert.match(session.requestTrace[1].request_body ?? '', /cmd_0=onChange/);
});

test('disk cache hits skip network requests', () => {
  const dir = mkdtempSync(join(tmpdir(), 'renta-open-cache-'));
  try {
    const key = computeCacheKey({ exercise: 2025, nif: '00000000T' });
    assert.equal(readDiskCache(dir, key), null);
    writeDiskCache(dir, key, { ok: true, casillas: { cas001: '100,00' } });
    const cached = readDiskCache<{ ok: boolean; casillas: Record<string, string> }>(dir, key);
    assert.deepEqual(cached, { ok: true, casillas: { cas001: '100,00' } });
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test('cache keys include nested values and ignore object property order at every depth', () => {
  const first = { input: { casillas: { '0465': 1200, '0505': 30000 }, declarante: { nif: '00000000T', nombre: 'A' } } };
  const different = { input: { casillas: { '0465': 1201, '0505': 30000 }, declarante: { nif: '00000000T', nombre: 'A' } } };
  const reordered = { input: { declarante: { nombre: 'A', nif: '00000000T' }, casillas: { '0505': 30000, '0465': 1200 } } };
  assert.notEqual(computeCacheKey(first), computeCacheKey(different));
  assert.equal(computeCacheKey(first), computeCacheKey(reordered));
});

test('ZkSession aborts cleanly on HTTP 429 and AEAT error 9003', async () => {
  const fetch429: typeof fetch = async () => new Response('Too Many Requests', { status: 429 });
  const s429 = new ZkSession({ minDelayMs: 0, fetchImpl: fetch429 });
  await assert.rejects(
    () => s429.open('https://example.invalid/open'),
    (err: unknown) => err instanceof ZkError && err.code === 'RATE_LIMIT' && err.status === 429,
  );

  const fetch9003: typeof fetch = async () =>
    new Response('<html><body>Error en el acceso. Código: 9003</body></html>', { status: 200 });
  const s9003 = new ZkSession({ minDelayMs: 0, fetchImpl: fetch9003 });
  await assert.rejects(
    () => s9003.open('https://example.invalid/open'),
    (err: unknown) => err instanceof ZkError && err.code === 'AEAT_9003',
  );

  const fetchBlocked: typeof fetch = async () =>
    new Response('<html><body>Contenido improcedente</body></html>', { status: 200 });
  const blocked = new ZkSession({ minDelayMs: 0, fetchImpl: fetchBlocked });
  await assert.rejects(
    () => blocked.open('https://example.invalid/open'),
    (err: unknown) => err instanceof ZkError && err.code === 'STATE_ERROR',
  );
});

test('parseSpanishNumber and formatSpanishNumber handle AEAT formats', () => {
  assert.equal(parseSpanishNumber('5.789,00'), 5789);
  assert.equal(parseSpanishNumber('-1.234,56'), -1234.56);
  assert.equal(parseSpanishNumber('0,00'), 0);
  assert.equal(parseSpanishNumber('1.234.567,89 €'), 1234567.89);
  assert.equal(parseSpanishNumber('&nbsp;35.000,50&nbsp;'), 35000.5);
  assert.equal(parseSpanishNumber(''), null);
  assert.equal(parseSpanishNumber('Total'), null);

  assert.equal(formatSpanishNumber(35000), '35000,00');
  assert.equal(formatSpanishNumber(-1234.5), '-1234,50');
  assert.equal(formatSpanishNumber('2200,00'), '2200,00');
});

test('datebox change data includes the raw date value required by Renta WEB', () => {
  assert.deepEqual(inputChangeData('01/01/1990', true), {
    value: '01/01/1990', rawValue: '01/01/1990', start: 10,
  });
  assert.deepEqual(inputChangeData('CONYUGE PRUEBA'), {
    value: 'CONYUGE PRUEBA', start: 14,
  });
});

test('parseDatosResumenHtml extracts resumen labels and casilla codes', () => {
  const html = `
    <table class="tablaResumen">
      <tr><th>Concepto</th><th>Casilla</th><th>Importe</th></tr>
      <tr><td>Base imponible general&nbsp;</td><td>[0435]</td><td class="num">28.500,00</td></tr>
      <tr><td>Base liquidable general sometida a gravamen</td><td>[0505]</td><td class="num">28.500,00</td></tr>
      <tr><td>M&iacute;nimo personal y familiar. Parte estatal</td><td>[0519]</td><td class="num">5.550,00</td></tr>
      <tr><td>Mínimo personal y familiar. Parte autonómica</td><td>0520</td><td class="num">5.789,00</td></tr>
      <tr><td>Cuota íntegra estatal</td><td>[0545]</td><td class="num">2.412,50</td></tr>
      <tr><td>Cuota íntegra autonómica</td><td>[0546]</td><td class="num">2.501,10</td></tr>
      <tr><td>Resultado de la declaración</td><td></td><td class="num">-1.234,56</td></tr>
    </table>
  `;

  const parsed = parseDatosResumenHtml(html);
  assert.equal(parsed.resumen['Base imponible general'], 28500);
  assert.equal(parsed.resumen['Base liquidable general sometida a gravamen'], 28500);
  assert.equal(parsed.resumen['Mínimo personal y familiar. Parte estatal'], 5550);
  assert.equal(parsed.resumen['Mínimo personal y familiar. Parte autonómica'], 5789);
  assert.equal(parsed.resumen['Cuota íntegra estatal'], 2412.5);
  assert.equal(parsed.resumen['Cuota íntegra autonómica'], 2501.1);
  assert.equal(parsed.resumen['Resultado de la declaración'], -1234.56);

  assert.equal(parsed.casillas['0435'], 28500);
  assert.equal(parsed.casillas['0505'], 28500);
  assert.equal(parsed.casillas['0519'], 5550);
  assert.equal(parsed.casillas['0520'], 5789);
  assert.equal(parsed.casillas['0545'], 2412.5);
  assert.equal(parsed.casillas['0546'], 2501.1);
});

test('parseDatosResumenHtml maps key Renta WEB summary labels when codes are omitted', () => {
  const html = `<table><tr><td>Base liquidable general sometida a gravamen</td><td>28.500,00</td></tr>
    <tr><td>Mínimo personal y familiar. Parte estatal</td><td>5.550,00</td></tr>
    <tr><td>Cuota íntegra estatal</td><td>2.412,50</td></tr>
    <tr><td>Cuota íntegra autonómica</td><td>2.501,10</td></tr>
    <tr><td>Cuota líquida estatal incrementada</td><td>1.800,25</td></tr>
    <tr><td>Cuota líquida autonómica incrementada</td><td>1.910,75</td></tr>
    <tr><td>Cuota resultante de la autoliquidación</td><td>3.711,00</td></tr>
    <tr><td>Retenciones y demás pagos a cuenta</td><td>3.125,00</td></tr></table>`;
  const parsed = parseDatosResumenHtml(html);
  assert.deepEqual(parsed.casillas, {
    '0505': 28500,
    '0519': 5550,
    '0545': 2412.5,
    '0546': 2501.1,
    '0570': 1800.25,
    '0571': 1910.75,
    '0595': 3711,
    '0609': 3125,
  });
});

test('applyRs unwraps {$u: uuid} targets in outer, setAttr, and preserves same-UUID outer replacement', async () => {
  let postCount = 0;
  const mockFetch: typeof fetch = async (_input, init) => {
    const method = init?.method ?? 'GET';
    if (method === 'GET') {
      return new Response(SAMPLE_HTML, { status: 200 });
    }
    postCount++;
    if (postCount === 1) {
      return new Response(
        JSON.stringify({
          rs: [
            ['setAttr', [{ $u: 'nif' }, 'value', '12345678Z']],
            [
              'outer',
              [
                { $u: 'summary-container' },
                "['zul.wgt.Div','wInclRes',{id:'inclResDf'},{},[['zul.wgt.Html','wDatosRes',{id:'datosResumen',content:'<table><tr><td>Resultado de la declaración</td><td>[0670]</td><td>5.789,00</td></tr></table>'},{},[]]]]",
              ],
            ],
          ],
        }),
        { status: 200, headers: { 'content-type': 'application/json' } },
      );
    }
    // Same-UUID in-place outer replacement must NOT remove the widget from parent.children
    return new Response(
      JSON.stringify({
        rs: [
          [
            'outer',
            [
              { $u: 'wInclRes' },
              "['zul.wgt.Div','wInclRes',{id:'inclResDf'},{},[['zul.wgt.Html','wDatosRes',{id:'datosResumen',content:'<table><tr><td>Resultado de la declaración</td><td>[0670]</td><td>1.234,56</td></tr></table>'},{},[]]]]",
            ],
          ],
        ],
      }),
      { status: 200, headers: { 'content-type': 'application/json' } },
    );
  };

  const session = new ZkSession({ minDelayMs: 0, fetchImpl: mockFetch });
  await session.open(
    'https://www2.agenciatributaria.gob.es/wlpl/PARE-RW25/OPEN/index.zul?TACCESO=COLAB&EJER=2025',
  );

  await session.sendEvents([{ uuid: 'w39Pyf', cmd: 'onClick', data: {} }]);
  assert.equal(session.widgetMap.get('nif')?.props.value, '12345678Z');
  assert.equal(session.widgetMap.get('wInclRes')?.props.id, 'inclResDf');
  const html1 = findDatosResumenHtml(session.widgets);
  assert.ok(html1);
  assert.equal(parseDatosResumenHtml(html1).casillas['0670'], 5789);

  await session.sendEvents([{ uuid: 'wInclRes', cmd: 'onClick', data: {} }]);
  const html2 = findDatosResumenHtml(session.widgets);
  assert.ok(html2);
  assert.equal(parseDatosResumenHtml(html2).casillas['0670'], 1234.56);
});

test('applyRs indexes Listitems delivered through ZK setAttrs itemsInvalid_', async () => {
  const mockFetch: typeof fetch = async (_input, init) => {
    if ((init?.method ?? 'GET') === 'GET') {
      const html = SAMPLE_HTML.replace(
        "['zul.wgt.Div','summary-container',{id:'summaryContainer'}, {}, []]",
        "['zul.sel.Listbox','summary-container',{id:'lbdescripcion'}, {}, []]",
      );
      return new Response(html, { status: 200 });
    }
    return new Response(JSON.stringify({ rs: [[
      'setAttrs', [{ $u: 'summary-container' }, ['itemsInvalid_', [[
        'zul.sel.Listitem', 'activity-899', { _loaded: true, _index: 0 }, {}, [
          ['zul.sel.Listcell', 'activity-code', { label: '899' }, {}, []],
        ],
      ]], '_lastoffset', 0]],
    ]] }), { status: 200, headers: { 'content-type': 'application/json' } });
  };
  const session = new ZkSession({ minDelayMs: 0, fetchImpl: mockFetch });
  await session.open('https://www2.agenciatributaria.gob.es/wlpl/PARE-RW25/OPEN/index.zul?TACCESO=COLAB&EJER=2025');
  await session.sendEvents([{ uuid: 'w39Pyf', cmd: 'onClick', data: {} }]);
  assert.equal(session.widgetMap.get('activity-899')?.parentUuid, 'summary-container');
  assert.equal(findWidgets(session.widgets, (widget) => widget.props.label === '899').length, 1);
});
