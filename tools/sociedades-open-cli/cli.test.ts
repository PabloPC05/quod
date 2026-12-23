import assert from 'node:assert/strict';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { describe, it } from 'node:test';
import {
  ZkError,
  ZkSession,
  computeCacheKey,
  extractTextNodes,
  findWidgets,
  formatSpanishNumber,
  parseSpanishNumber,
  parseZkHtml,
  readDiskCache,
  writeDiskCache,
} from './zk_client.ts';

const SAMPLE_HTML = `<html><head><title>Modelo 200. Sociedades 2025</title></head><body><script>
zkmx(['zk.Desktop','root',{dt:'z_CanfhRjVZ0h7eFsyRf8gNg',uu:'/wlpl/FWSO-FW25/soda/zkau',cu:'/wlpl/FWSO-FW25',ru:'/OPEN/index.zul'}, {}, [
 ['zul.wgt.Label','header',{value:'Impuesto de Sociedades. Autoliquidación. Modelo 200'}, {}, []],
 ['zul.wgt.Label','open',{value:'Datos Identificativos OPEN'}, {}, []],
 ['zul.inp.Textbox','nif',{id:'NIF'}, {}, []],
 ['zul.inp.Textbox','nombre',{id:'NOMBRE'}, {}, []],
 ['zul.inp.Textbox','ejercicio',{id:'T1_EJERCICIO',_value:'2025'}, {}, []],
 ['zul.wgt.Button','cargar',{label:'Cargar',upload:'true,accept=.ses'}, {}, []],
 ['zul.wgt.Button','importar',{label:'Importar',upload:'true'}, {}, []],
 ['zul.wgt.Button','aceptar',{label:'Aceptar'}, {}, []],
 ['zul.wgt.Button','aplicar',{label:'Aplicar'}, {}, []],
 ['zul.inp.Textbox','j0IE3q',{id:'TEST_INPUT'}, {}, []],
 ['zul.wgt.Button','j0IEkq',{id:'TEST_BUTTON'}, {}, []]
]])</script></body></html>`;

describe('parseZkHtml (self-contained Sociedades WEB Open 2025 fixture)', () => {
  it('extrae title, dtid, zkauPath y widgets representativos del bootstrap ZK', () => {
    const page = parseZkHtml(SAMPLE_HTML);

    assert.equal(page.title, 'Modelo 200. Sociedades 2025');
    assert.equal(page.dtid, 'z_CanfhRjVZ0h7eFsyRf8gNg');
    assert.equal(page.zkauPath, '/wlpl/FWSO-FW25/soda/zkau');
    assert.equal(page.contextPath, '/wlpl/FWSO-FW25');
    assert.equal(page.requestPath, '/OPEN/index.zul');
    assert.ok(page.widgets.length > 0, 'Debe contener widgets raíz');

    const buttons = findWidgets(page.widgets, (w) => w.type === 'zul.wgt.Button');
    const labels = buttons.map((b) => String(b.props.label ?? ''));

    assert.ok(labels.includes('Cargar'), `Botón "Cargar" no encontrado en: ${labels.join(', ')}`);
    assert.ok(labels.includes('Importar'), `Botón "Importar" no encontrado en: ${labels.join(', ')}`);
    assert.ok(labels.includes('Aceptar'), `Botón "Aceptar" no encontrado en: ${labels.join(', ')}`);
    assert.ok(labels.includes('Aplicar'), `Botón "Aplicar" no encontrado en: ${labels.join(', ')}`);

    const cargarBtn = buttons.find((b) => b.props.label === 'Cargar');
    assert.match(String(cargarBtn?.props.upload ?? ''), /\.ses/);

    const nif = findWidgets(page.widgets, (w) => w.props.id === 'NIF')[0];
    const nombre = findWidgets(page.widgets, (w) => w.props.id === 'NOMBRE')[0];
    const ejercicio = findWidgets(page.widgets, (w) => w.props.id === 'T1_EJERCICIO')[0];
    assert.ok(nif, 'Debe existir textbox NIF');
    assert.ok(nombre, 'Debe existir textbox NOMBRE');
    assert.equal(ejercicio?.props._value, '2025');

    const texts = extractTextNodes(page.widgets);
    assert.ok(texts.some((t) => t.includes('Modelo 200')));
    assert.ok(texts.some((t) => t.includes('Datos Identificativos OPEN')));
  });
});

describe('ZkSession (mocked fetch)', () => {
  it('persiste cookies, codifica eventos zkau y actualiza el árbol con rs', async () => {
    const calls: Array<{ url: string; init?: RequestInit }> = [];
    const mockFetch: typeof fetch = async (input, init) => {
      const url = typeof input === 'string' ? input : input.toString();
      calls.push({ url, init });

      if (calls.length === 1) {
        const headers = new Headers({ 'content-type': 'text/html; charset=UTF-8' });
        headers.append('set-cookie', 'JSESSIONID=ABC123; Path=/wlpl/FWSO-FW25; HttpOnly');
        headers.append('set-cookie', 'AEAT_NODE=node07; Path=/');
        return new Response(SAMPLE_HTML, { status: 200, headers });
      }

      return new Response(
        JSON.stringify({
          rs: [
            ['setAttr', [{ $: 'j0IE3q' }, 'value', 'B12345678']],
            ['rm', ['j0IEkq']],
          ],
          rid: 1,
        }),
        { status: 200, headers: { 'content-type': 'application/json' } },
      );
    };

    const session = new ZkSession({ minDelayMs: 0, fetchImpl: mockFetch });
    const page = await session.open('https://www2.agenciatributaria.gob.es/wlpl/FWSO-FW25/OPEN/index.zul');
    assert.equal(page.dtid, 'z_CanfhRjVZ0h7eFsyRf8gNg');
    assert.equal(session.cookies.size, 2);

    const out = await session.sendEvents([
      { uuid: 'j0IE3q', cmd: 'onChange', data: { value: 'B12345678' } },
      { uuid: 'j0IEkq', cmd: 'onClick', data: {} },
    ]);

    assert.equal(calls.length, 2);
    const secondHeaders = calls[1].init?.headers as Record<string, string>;
    assert.match(secondHeaders.Cookie, /JSESSIONID=ABC123/);
    assert.match(secondHeaders.Cookie, /AEAT_NODE=node07/);
    assert.match(secondHeaders['Content-Type'], /application\/x-www-form-urlencoded/);

    const body = new URLSearchParams(String(calls[1].init?.body ?? ''));
    assert.equal(body.get('dtid'), 'z_CanfhRjVZ0h7eFsyRf8gNg');
    assert.equal(body.get('cmd_0'), 'onChange');
    assert.equal(body.get('uuid_0'), 'j0IE3q');
    assert.equal(body.get('data_0'), JSON.stringify({ value: 'B12345678' }));
    assert.equal(body.get('cmd_1'), 'onClick');
    assert.equal(body.get('uuid_1'), 'j0IEkq');

    assert.equal(out.rs.length, 2);
    assert.equal(session.getWidgetByUuid('j0IE3q')?.props.value, 'B12345678');
    assert.equal(session.getWidgetByUuid('j0IEkq'), undefined);
  });

  it('aborta limpiamente ante HTTP 429', async () => {
    const mockFetch: typeof fetch = async () =>
      new Response('Too Many Requests', { status: 429 });

    const session = new ZkSession({ minDelayMs: 0, fetchImpl: mockFetch });
    await assert.rejects(
      () => session.open('https://www2.agenciatributaria.gob.es/wlpl/FWSO-FW25/OPEN/index.zul'),
      (err: unknown) => {
        assert.ok(err instanceof ZkError);
        assert.equal(err.code, 'HTTP_429');
        assert.equal(err.status, 429);
        return true;
      },
    );
  });

  it('aborta limpiamente ante error AEAT 9003', async () => {
    const mockFetch: typeof fetch = async () =>
      new Response('<html><body>ErrorCode: 9003 Acceso bloqueado temporalmente</body></html>', {
        status: 200,
        headers: { 'content-type': 'text/html' },
      });

    const session = new ZkSession({ minDelayMs: 0, fetchImpl: mockFetch });
    await assert.rejects(
      () => session.open('https://www2.agenciatributaria.gob.es/wlpl/FWSO-FW25/OPEN/index.zul'),
      (err: unknown) => {
        assert.ok(err instanceof ZkError);
        assert.equal(err.code, 'AEAT_9003');
        return true;
      },
    );
  });

  it('reutiliza la caché SHA-256 en disco evitando llamadas de red', () => {
    const dir = mkdtempSync(join(tmpdir(), 'sociedades-cli-cache-'));
    try {
      const key = computeCacheKey({ simulator: 'sociedades-web-open', nif: 'B12345678' });
      assert.equal(readDiskCache(dir, key), null);
      const payload = { ok: true, dtid: 'z_test', casillas: { T00006: true } };
      writeDiskCache(dir, key, payload);
      const hit = readDiskCache<typeof payload>(dir, key);
      assert.deepEqual(hit, payload);
    } finally {
      rmSync(dir, { recursive: true, force: true });
    }
  });

  it('desenvuelve objetivos {"$u": "uuid"} en outer, addAft, addBfr, setAttrs y rm', async () => {
    let callCount = 0;
    const mockFetch: typeof fetch = async () => {
      callCount++;
      if (callCount === 1) {
        return new Response(SAMPLE_HTML, {
          status: 200,
          headers: { 'content-type': 'text/html; charset=UTF-8' },
        });
      }
      return new Response(
        JSON.stringify({
          rs: [
            ['setAttrs', [{ $u: 'j0IE3q' }, { value: 'B12345674', disabled: true }]],
            [
              'outer',
              [
                { $u: 'j0IE3q' },
                "['zul.inp.Textbox','NEW_NIF',{id:'NIF',value:'B99999999'},{},[]]",
              ],
            ],
            [
              'addAft',
              [
                { $u: 'NEW_NIF' },
                "['zul.wnd.Window','WIN_AFTER',{id:'winDlgEstadoDeCuentas'},{},[]]",
              ],
            ],
            [
              'addBfr',
              [
                { $u: 'NEW_NIF' },
                "['zul.wgt.Label','LBL_BEFORE',{id:'lblBefore',value:'ok'},{},[]]",
              ],
            ],
          ],
          rid: 2,
        }),
        { status: 200, headers: { 'content-type': 'application/json' } },
      );
    };

    const session = new ZkSession({ minDelayMs: 0, fetchImpl: mockFetch });
    await session.open('https://www2.agenciatributaria.gob.es/wlpl/FWSO-FW25/OPEN/index.zul');
    assert.ok(session.getWidgetByUuid('j0IE3q'), 'Debe existir el widget original j0IE3q');

    await session.sendEvents([{ uuid: 'j0IE3q', cmd: 'onClick', data: {} }]);

    assert.equal(session.getWidgetByUuid('j0IE3q'), undefined, 'j0IE3q debe haber sido reemplazado por outer');
    const replaced = session.getWidgetByUuid('NEW_NIF');
    assert.ok(replaced, 'Debe existir el widget de reemplazo NEW_NIF');
    assert.equal(replaced?.props.value, 'B99999999');

    assert.ok(session.getWidgetById('winDlgEstadoDeCuentas'), 'addAft debe haber insertado winDlgEstadoDeCuentas');
    assert.ok(session.getWidgetById('lblBefore'), 'addBfr debe haber insertado lblBefore');
  });
});

describe('parseSpanishNumber / formatSpanishNumber', () => {
  it('parsea importes en formato español correctamente', () => {
    assert.equal(parseSpanishNumber('100.000,00'), 100000);
    assert.equal(parseSpanishNumber('-12.345,67'), -12345.67);
    assert.equal(parseSpanishNumber('0,00'), 0);
    assert.equal(parseSpanishNumber('1.234.567,89'), 1234567.89);
    assert.equal(parseSpanishNumber('  42,5 '), 42.5);
    assert.equal(parseSpanishNumber(''), null);
    assert.equal(parseSpanishNumber('01/01/2025'), null);
    assert.equal(parseSpanishNumber('abc'), null);
  });

  it('formatea números para onChange en formato decimal español', () => {
    assert.equal(formatSpanishNumber(100000), '100000,00');
    assert.equal(formatSpanishNumber(-12345.67), '-12345,67');
    assert.equal(formatSpanishNumber(0), '0,00');
    assert.equal(formatSpanishNumber('100.000,00'), '100000,00');
  });
});
