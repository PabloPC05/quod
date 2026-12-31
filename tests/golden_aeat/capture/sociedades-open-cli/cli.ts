#!/usr/bin/env node
/**
 * CLI HTTP puro para AEAT Sociedades WEB Open 2025 (Modelo 200).
 * Sin Playwright, sin Chromium, cero dependencias externas.
 */
import { readFileSync } from 'node:fs';
import { basename } from 'node:path';
import {
  ZkError,
  ZkSession,
  computeCacheKey,
  findWidgets,
  formatSpanishNumber,
  parseSpanishNumber,
  parseZkHtml,
  readDiskCache,
  writeDiskCache,
  type ZkEventInput,
  type ZkWidget,
} from './zk_client.ts';

export const DEFAULT_URL =
  'https://www2.agenciatributaria.gob.es/wlpl/FWSO-FW25/OPEN/index.zul';

const DEFAULT_NIF = 'B12345674';
const DEFAULT_NOMBRE = 'SOCIEDAD PRUEBA QUOD SL';
const DEFAULT_FECHA_INICIO = '01/01/2025';
const DEFAULT_FECHA_FINAL = '31/12/2025';
const DEFAULT_CARACTERES = ['INCN_1'];
const DEFAULT_ESTADO_CUENTAS = ['T00051', 'T00054'];
const DEFAULT_READ_CASILLAS = [
  '00500',
  '00550',
  '00552',
  '00558',
  '00562',
  '00582',
  '00592',
  '00599',
  '00621',
];

interface SimulateInput {
  nif?: string;
  nombre?: string;
  razon_social?: string;
  fecha_inicio?: string;
  fecha_final?: string;
  caracteres?: string[];
  estado_cuentas?: string[];
  casillas?: Record<string, number | string | boolean>;
  read_casillas?: string[];
  accept?: boolean;
}

interface WidgetSummaryItem {
  type: string;
  uuid: string;
  id?: string;
  label?: string;
  value?: string;
  tooltiptext?: string;
  upload?: string;
  disabled?: boolean;
  visible?: boolean;
}

function summarizeWidget(w: ZkWidget): WidgetSummaryItem {
  const item: WidgetSummaryItem = { type: w.type, uuid: w.uuid };
  if (typeof w.props.id === 'string') item.id = w.props.id;
  if (typeof w.props.label === 'string') item.label = w.props.label;
  if (typeof w.props.value === 'string') item.value = w.props.value;
  else if (typeof w.props._value === 'string') item.value = w.props._value;
  if (typeof w.props.tooltiptext === 'string') item.tooltiptext = w.props.tooltiptext;
  if (typeof w.props.upload === 'string') item.upload = w.props.upload;
  if (typeof w.props.disabled === 'boolean') item.disabled = w.props.disabled;
  if (typeof w.props.visible === 'boolean') item.visible = w.props.visible;
  return item;
}

function collectInteractiveSummary(widgets: ZkWidget[]) {
  const buttons = findWidgets(
    widgets,
    (w) => w.type === 'zul.wgt.Button' || w.type === 'zul.wgt.A',
  ).map(summarizeWidget);

  const inputs = findWidgets(
    widgets,
    (w) =>
      w.type === 'zul.inp.Textbox' ||
      w.type === 'zul.inp.Intbox' ||
      w.type === 'zul.inp.Decimalbox' ||
      w.type === 'zul.db.Datebox',
  ).map(summarizeWidget);

  const checkboxes = findWidgets(widgets, (w) => w.type === 'zul.wgt.Checkbox').map(
    summarizeWidget,
  );

  const windows = findWidgets(widgets, (w) => w.type === 'zul.wnd.Window').map(summarizeWidget);

  const casillaLabels = findWidgets(
    widgets,
    (w) =>
      w.type === 'zul.wgt.Label' &&
      typeof w.props.id === 'string' &&
      w.props.id.startsWith('idcasilla') &&
      typeof w.props.value === 'string' &&
      /^\d{5}$/.test(w.props.value),
  ).map((w) => ({
    uuid: w.uuid,
    id: String(w.props.id),
    casilla: String(w.props.value),
  }));

  const labels = findWidgets(
    widgets,
    (w) => w.type === 'zul.wgt.Label' && typeof w.props.value === 'string' && w.props.value.trim().length > 0,
  ).map(summarizeWidget);

  return {
    windows,
    buttons,
    inputs,
    checkboxes_count: checkboxes.length,
    casilla_labels_count: casillaLabels.length,
    sample_casillas: casillaLabels.slice(0, 15),
    labels_count: labels.length,
    sample_labels: labels.slice(0, 15),
  };
}

function isInputWidget(w: ZkWidget): boolean {
  return (
    w.type === 'zul.inp.Decimalbox' ||
    w.type === 'zul.inp.Textbox' ||
    w.type === 'zul.inp.Intbox'
  );
}

function getWidgetRawValue(w: ZkWidget): string | null {
  if (typeof w.props._value === 'string') return w.props._value;
  if (typeof w.props.value === 'string') return w.props.value;
  if (typeof w.props._value === 'number') return String(w.props._value);
  if (typeof w.props.value === 'number') return String(w.props.value);
  return null;
}

function inferCasillaCodeFromWidget(w: ZkWidget, siblings: ZkWidget[]): string | null {
  const id = typeof w.props.id === 'string' ? w.props.id : '';
  const idMatch = id.match(/^(?:cas(?:illa)?|T)?(\d{5})$/i);
  if (idMatch) return idMatch[1];

  const tip = typeof w.props.tooltiptext === 'string' ? w.props.tooltiptext : '';
  const tipMatch = tip.match(/(?:casilla\s*)?(\d{5})/i);
  if (tipMatch) return tipMatch[1];

  // Buscar etiqueta hermana con idcasillaXXXXX o value === XXXXX
  const myIdx = siblings.findIndex((s) => s.uuid === w.uuid);
  if (myIdx >= 0) {
    // Preferir etiqueta inmediatamente anterior o siguiente
    const ordered = [
      ...siblings.slice(0, myIdx).reverse(),
      ...siblings.slice(myIdx + 1),
    ];
    for (const sib of ordered) {
      if (sib.type !== 'zul.wgt.Label') continue;
      const sibId = typeof sib.props.id === 'string' ? sib.props.id : '';
      const sibIdMatch = sibId.match(/^idcasilla(\d{5})$/i);
      if (sibIdMatch) return sibIdMatch[1];
      const sibVal = typeof sib.props.value === 'string' ? sib.props.value.trim() : '';
      if (/^\d{5}$/.test(sibVal)) return sibVal;
    }
  }
  return null;
}

function extractVisibleCasillas(widgets: ZkWidget[]): Record<string, number> {
  const casillas: Record<string, number> = {};
  const walk = (list: ZkWidget[]): void => {
    for (const w of list) {
      if (isInputWidget(w)) {
        const raw = getWidgetRawValue(w);
        if (raw !== null) {
          const code = inferCasillaCodeFromWidget(w, list);
          if (code) {
            const num = parseSpanishNumber(raw);
            if (num !== null) {
              casillas[code] = num;
            }
          }
        }
      }
      if (w.children.length > 0) walk(w.children);
    }
  };
  walk(widgets);
  return casillas;
}

function findCasillaInput(widgets: ZkWidget[], code5: string): ZkWidget | undefined {
  // 1. Coincidencia directa por id
  const exactIdRe = new RegExp(`^(?:cas(?:illa)?|T)?${code5}$`, 'i');
  const byId = findWidgets(widgets, (w) => {
    if (!isInputWidget(w)) return false;
    const id = typeof w.props.id === 'string' ? w.props.id : '';
    return exactIdRe.test(id);
  })[0];
  if (byId) return byId;

  // 2. Coincidencia por tooltiptext
  const byTip = findWidgets(widgets, (w) => {
    if (!isInputWidget(w)) return false;
    const tip = typeof w.props.tooltiptext === 'string' ? w.props.tooltiptext : '';
    return tip.includes(code5);
  })[0];
  if (byTip) return byTip;

  // 3. Coincidencia por etiqueta hermana (idcasillaXXXXX o value === XXXXX)
  let found: ZkWidget | undefined;
  const walk = (list: ZkWidget[], parentList: ZkWidget[] | null): void => {
    if (found) return;
    for (let i = 0; i < list.length; i++) {
      const w = list[i];
      if (w.type === 'zul.wgt.Label') {
        const id = typeof w.props.id === 'string' ? w.props.id : '';
        const val = typeof w.props.value === 'string' ? w.props.value.trim() : '';
        if (id === `idcasilla${code5}` || val === code5) {
          // Buscar input en los hermanos posteriores primero, luego anteriores
          const after = list.slice(i + 1).map((x) => (isInputWidget(x) ? x : findWidgets(x.children, isInputWidget)[0])).find(Boolean);
          if (after) {
            found = after;
            return;
          }
          const before = list.slice(0, i).reverse().map((x) => (isInputWidget(x) ? x : findWidgets(x.children, isInputWidget)[0])).find(Boolean);
          if (before) {
            found = before;
            return;
          }
          // Subir un nivel (abuelo) si la etiqueta está envuelta en un div/cell
          if (parentList) {
            const pInput = findWidgets(parentList, isInputWidget)[0];
            if (pInput) {
              found = pInput;
              return;
            }
          }
        }
      }
      if (w.children.length > 0) walk(w.children, list);
    }
  };
  walk(widgets, null);
  return found;
}

function isEnteredModelo200(widgets: ZkWidget[]): boolean {
  const knownIds = new Set(['btBuscarCasilla', 'btApartados', 'btnSiguiente']);
  const byId = findWidgets(
    widgets,
    (w) => typeof w.props.id === 'string' && knownIds.has(w.props.id),
  );
  if (byId.length > 0) return true;
  const byLabel = findWidgets(
    widgets,
    (w) =>
      w.type === 'zul.wgt.Button' &&
      typeof w.props.label === 'string' &&
      /(?:validar\s+declaraci[oó]n|exportar|buscar\s+casilla)/i.test(w.props.label),
  );
  return byLabel.length > 0;
}

function findInScope(widgets: ZkWidget[], id: string): ZkWidget | undefined {
  return findWidgets(widgets, (w) => w.props.id === id)[0];
}

function findSearchDialog(widgets: ZkWidget[]): ZkWidget | undefined {
  const windows = findWidgets(widgets, (w) => w.type === 'zul.wnd.Window');
  const withTb = windows.find((win) => Boolean(findInScope(win.children, 'tbNumCasilla')));
  if (withTb) return withTb;
  const candidates = windows.filter(
    (win) =>
      win.props.id !== 'winDatosIdentificativosOpen' &&
      win.props.id !== 'winDlgEstadoDeCuentas',
  );
  return candidates.length > 0 ? candidates[candidates.length - 1] : undefined;
}

async function navigateToCasilla(
  session: ZkSession,
  code5: string,
  jsonMode: boolean,
): Promise<boolean> {
  const buscarBtn =
    findInScope(session.widgets, 'btBuscarCasilla') ??
    findWidgets(
      session.widgets,
      (w) =>
        w.type === 'zul.wgt.Button' &&
        (typeof w.props.label === 'string' && /buscar\s*casilla/i.test(w.props.label) ||
          typeof w.props.tooltiptext === 'string' && /buscar\s*casilla/i.test(w.props.tooltiptext)),
    )[0];

  if (!buscarBtn) {
    return false;
  }

  logStderr(`[simulate] Navegando a casilla ${code5} vía btBuscarCasilla...`, jsonMode);
  await session.sendEvents([{ uuid: buscarBtn.uuid, cmd: 'onClick', data: {} }]);

  let dialog = findSearchDialog(session.widgets);
  let scope = dialog ? dialog.children : session.widgets;

  const textbox =
    findInScope(scope, 'tbNumCasilla') ??
    findWidgets(scope, (w) => w.type === 'zul.inp.Textbox' || w.type === 'zul.inp.Intbox')[0];

  if (!textbox) {
    return false;
  }

  const searchBtn =
    findInScope(scope, 'btSearchCasilla') ??
    findWidgets(
      scope,
      (w) =>
        w.type === 'zul.wgt.Button' &&
        w.props.id !== 'btAceptar' &&
        ((typeof w.props.id === 'string' && /search|buscar/i.test(w.props.id)) ||
          (typeof w.props.label === 'string' && /buscar/i.test(w.props.label)) ||
          (typeof w.props.tooltiptext === 'string' && /buscar/i.test(w.props.tooltiptext))),
    )[0];

  const searchEvents: ZkEventInput[] = [
    { uuid: textbox.uuid, cmd: 'onChange', data: { value: code5 } },
  ];
  if (searchBtn) {
    searchEvents.push({ uuid: searchBtn.uuid, cmd: 'onClick', data: {} });
  }
  await session.sendEvents(searchEvents);

  // Re-localizar diálogo tras la respuesta de búsqueda por si actualizó el botón Aceptar
  dialog = findSearchDialog(session.widgets);
  scope = dialog ? dialog.children : session.widgets;

  const acceptBtn =
    findInScope(scope, 'btAceptar') ??
    findWidgets(
      scope,
      (w) =>
        w.type === 'zul.wgt.Button' &&
        typeof w.props.label === 'string' &&
        /(?:ir\s+a\s+la\s+p[áa]gina|aceptar)/i.test(w.props.label),
    )[0];

  if (acceptBtn) {
    await session.sendEvents([{ uuid: acceptBtn.uuid, cmd: 'onClick', data: {} }]);
  }

  return true;
}

function parseFlags(argv: string[]): { positionals: string[]; flags: Record<string, string | boolean> } {
  const positionals: string[] = [];
  const flags: Record<string, string | boolean> = {};
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg.startsWith('--')) {
      const name = arg.slice(2);
      const next = argv[i + 1];
      if (next !== undefined && !next.startsWith('--')) {
        flags[name] = next;
        i++;
      } else {
        flags[name] = true;
      }
    } else {
      positionals.push(arg);
    }
  }
  return { positionals, flags };
}

function logStderr(msg: string, jsonMode: boolean): void {
  if (!jsonMode) {
    process.stderr.write(`${msg}\n`);
  }
}

function outputJson(obj: unknown): void {
  process.stdout.write(`${JSON.stringify(obj, null, 2)}\n`);
}

function cmdInspectHtml(filePath: string, jsonMode: boolean): void {
  const html = readFileSync(filePath, 'utf8');
  const page = parseZkHtml(html);
  const summary = collectInteractiveSummary(page.widgets);
  const result = {
    ok: true,
    file: filePath,
    title: page.title,
    dtid: page.dtid,
    zkauPath: page.zkauPath,
    contextPath: page.contextPath,
    requestPath: page.requestPath,
    rootUuid: page.rootUuid,
    au_commands_count: page.auCommands.length,
    widgets_summary: summary,
  };
  if (jsonMode) {
    outputJson(result);
    return;
  }
  console.log(`Title:    ${result.title}`);
  console.log(`dtid:     ${result.dtid}`);
  console.log(`zkauPath: ${result.zkauPath}`);
  console.log(`Buttons (${summary.buttons.length}):`);
  for (const b of summary.buttons) {
    console.log(`  - [${b.uuid}] id=${b.id ?? '-'} label=${JSON.stringify(b.label ?? '')} upload=${b.upload ?? '-'}`);
  }
  console.log(`Inputs (${summary.inputs.length}):`);
  for (const inp of summary.inputs) {
    console.log(`  - [${inp.uuid}] id=${inp.id ?? '-'} value=${JSON.stringify(inp.value ?? '')} disabled=${Boolean(inp.disabled)}`);
  }
  console.log(`Checkboxes: ${summary.checkboxes_count}, Casilla labels: ${summary.casilla_labels_count}`);
}

async function cmdProbe(flags: Record<string, string | boolean>, jsonMode: boolean): Promise<void> {
  const url = typeof flags.url === 'string' ? flags.url : DEFAULT_URL;
  const minDelayMs = typeof flags['min-delay-ms'] === 'string' ? Number(flags['min-delay-ms']) : 2000;
  const session = new ZkSession({ minDelayMs });
  logStderr(`[probe] Abriendo ${url} ...`, jsonMode);
  const page = await session.open(url);
  const summary = collectInteractiveSummary(page.widgets);
  const buttonLabels = summary.buttons.map((b) => b.label ?? '').filter(Boolean);
  const hasImportar = buttonLabels.some((l) => /importar/i.test(l));
  const hasCargar = buttonLabels.some((l) => /cargar/i.test(l));
  const hasAceptar = buttonLabels.some((l) => /aceptar/i.test(l));
  const hasNuevaDeclaracion = buttonLabels.some((l) => /nueva\s+declaraci[oó]n/i.test(l));
  const ready = Boolean(page.dtid && page.zkauPath && (hasImportar || hasCargar || hasAceptar));

  const result = {
    ok: ready,
    simulator: 'sociedades-web-open',
    source_exercise: 2025,
    url: session.entryUrl,
    title: page.title,
    dtid: page.dtid,
    zkauPath: page.zkauPath,
    cookies_count: session.cookies.size,
    detected: {
      importar: hasImportar,
      cargar: hasCargar,
      aceptar: hasAceptar,
      nueva_declaracion: hasNuevaDeclaracion,
    },
    widgets_summary: summary,
  };

  if (jsonMode) {
    outputJson(result);
    return;
  }
  console.log(`Probe ${ready ? 'OK' : 'INCOMPLETE'} — dtid=${page.dtid} zkau=${page.zkauPath}`);
  console.log(`Buttons: ${buttonLabels.join(', ')}`);
}

async function cmdSimulate(flags: Record<string, string | boolean>, jsonMode: boolean): Promise<void> {
  const url = typeof flags.url === 'string' ? flags.url : DEFAULT_URL;
  const cacheDir = typeof flags['cache-dir'] === 'string' ? flags['cache-dir'] : undefined;
  const minDelayMs = typeof flags['min-delay-ms'] === 'string' ? Number(flags['min-delay-ms']) : 2000;
  const verbose = Boolean(flags.verbose);
  const boePath = typeof flags.boe === 'string' ? flags.boe : undefined;
  const sesPath = typeof flags.ses === 'string' ? flags.ses : undefined;
  const inputPath = typeof flags.input === 'string' ? flags.input : undefined;

  let mode: 'boe' | 'ses' | 'input' | 'blank' = 'blank';
  let payloadRaw = '';
  if (boePath) {
    mode = 'boe';
    payloadRaw = readFileSync(boePath, 'utf8');
  } else if (sesPath) {
    mode = 'ses';
    payloadRaw = readFileSync(sesPath, 'base64');
  } else if (inputPath) {
    mode = 'input';
    payloadRaw = readFileSync(inputPath, 'utf8');
  }

  const cacheKey = computeCacheKey({
    simulator: 'sociedades-web-open',
    source_exercise: 2025,
    url,
    mode,
    payload: payloadRaw,
  });

  const cached = readDiskCache<Record<string, unknown>>(cacheDir, cacheKey);
  if (cached && !verbose) {
    logStderr(`[simulate] Cache hit (${cacheKey.slice(0, 12)})`, jsonMode);
    outputJson({ ...cached, cached: true });
    return;
  }

  const session = new ZkSession({ minDelayMs, cacheDir });
  logStderr(`[simulate] Abriendo ${url} (modo=${mode}) ...`, jsonMode);
  const page = await session.open(url);

  const inputApplied: Record<string, string | number | boolean> = {};
  let enteredModelo200 = false;

  if (mode === 'boe' && boePath) {
    const importarBtn = findWidgets(
      session.widgets,
      (w) => w.type === 'zul.wgt.Button' && typeof w.props.label === 'string' && /importar/i.test(w.props.label),
    )[0];
    if (!importarBtn) {
      throw new ZkError('PARSE_ERROR', 'No se encontró botón Importar en la página inicial');
    }
    await session.uploadFile(importarBtn.uuid, basename(boePath), payloadRaw, 'text/plain');
    enteredModelo200 = isEnteredModelo200(session.widgets);
  } else if (mode === 'ses' && sesPath) {
    const cargarBtn = findWidgets(
      session.widgets,
      (w) => w.type === 'zul.wgt.Button' && typeof w.props.label === 'string' && /cargar/i.test(w.props.label),
    )[0];
    if (!cargarBtn) {
      throw new ZkError('PARSE_ERROR', 'No se encontró botón Cargar (.ses) en la página inicial');
    }
    await session.uploadFile(
      cargarBtn.uuid,
      basename(sesPath),
      readFileSync(sesPath),
      'application/octet-stream',
    );
    enteredModelo200 = isEnteredModelo200(session.widgets);
  } else {
    const inputData: SimulateInput =
      mode === 'input' && payloadRaw ? (JSON.parse(payloadRaw) as SimulateInput) : {};

    const nif = inputData.nif ?? DEFAULT_NIF;
    const nombre = inputData.nombre ?? inputData.razon_social ?? DEFAULT_NOMBRE;
    const fechaInicio = inputData.fecha_inicio ?? DEFAULT_FECHA_INICIO;
    const fechaFinal = inputData.fecha_final ?? DEFAULT_FECHA_FINAL;
    const caracteres = inputData.caracteres ?? DEFAULT_CARACTERES;
    const estadoCuentas = inputData.estado_cuentas ?? DEFAULT_ESTADO_CUENTAS;
    const readCasillas = inputData.read_casillas ?? DEFAULT_READ_CASILLAS;

    if (inputData.accept !== false) {
      // Paso 1: Datos identificativos iniciales (NIF, NOMBRE, btAceptar)
      const step1Events: ZkEventInput[] = [];
      const winInit = session.getWidgetById('winDatosIdentificativosOpen');
      const initScope = winInit ? winInit.children : session.widgets;
      const nifWidget = findInScope(initScope, 'NIF');
      if (nifWidget) {
        step1Events.push({ uuid: nifWidget.uuid, cmd: 'onChange', data: { value: nif } });
        inputApplied.NIF = nif;
      }
      const nombreWidget = findInScope(initScope, 'NOMBRE');
      if (nombreWidget) {
        step1Events.push({ uuid: nombreWidget.uuid, cmd: 'onChange', data: { value: nombre } });
        inputApplied.NOMBRE = nombre;
      }
      const acceptInitBtn = findInScope(initScope, 'btAceptar');
      if (acceptInitBtn) {
        step1Events.push({ uuid: acceptInitBtn.uuid, cmd: 'onClick', data: {} });
      }
      if (step1Events.length > 0) {
        logStderr('[simulate] Paso 1: Enviando datos identificativos (NIF/NOMBRE/btAceptar)...', jsonMode);
        await session.sendEvents(step1Events);
      }

      // Paso 2: En el nuevo incPrincipal: fechas (con rawValue) y caracteres (INCN_1 / configurados)
      const incPrincipal = session.getWidgetById('incPrincipal');
      const incScope = incPrincipal ? incPrincipal.children : session.widgets;
      const step2Events: ZkEventInput[] = [];

      const fechaInicioWidget = findInScope(incScope, 'casfecha_inicio') ?? session.getWidgetById('casfecha_inicio');
      if (fechaInicioWidget) {
        step2Events.push({
          uuid: fechaInicioWidget.uuid,
          cmd: 'onChange',
          data: { value: fechaInicio, rawValue: fechaInicio, start: fechaInicio.length },
        });
        inputApplied.casfecha_inicio = fechaInicio;
      }
      const fechaFinalWidget = findInScope(incScope, 'casfecha_final') ?? session.getWidgetById('casfecha_final');
      if (fechaFinalWidget) {
        step2Events.push({
          uuid: fechaFinalWidget.uuid,
          cmd: 'onChange',
          data: { value: fechaFinal, rawValue: fechaFinal, start: fechaFinal.length },
        });
        inputApplied.casfecha_final = fechaFinal;
      }
      for (const carId of caracteres) {
        const carWidget = findInScope(incScope, carId) ?? session.getWidgetById(carId);
        if (carWidget) {
          step2Events.push({ uuid: carWidget.uuid, cmd: 'onCheck', data: { '': true } });
          inputApplied[carId] = true;
        }
      }
      if (step2Events.length > 0) {
        logStderr('[simulate] Paso 2: Configurando fechas y caracteres de declaración...', jsonMode);
        await session.sendEvents(step2Events);
      }

      // Paso 3: Click separado en btAplicar -> abre winDlgEstadoDeCuentas
      const aplicarBtn =
        findInScope(session.getWidgetById('incPrincipal')?.children ?? session.widgets, 'btAplicar') ??
        session.getWidgetById('btAplicar');
      if (aplicarBtn) {
        logStderr('[simulate] Paso 3: Pulsando btAplicar...', jsonMode);
        await session.sendEvents([{ uuid: aplicarBtn.uuid, cmd: 'onClick', data: {} }]);
      }

      // Paso 4: Diálogo winDlgEstadoDeCuentas: checkboxes T00051/T00054 y btAceptar separado
      const dlgCuentas = session.getWidgetById('winDlgEstadoDeCuentas');
      const dlgScope = dlgCuentas ? dlgCuentas.children : session.widgets;
      const step4CheckEvents: ZkEventInput[] = [];
      for (const ecId of estadoCuentas) {
        const ecWidget = findInScope(dlgScope, ecId) ?? session.getWidgetById(ecId);
        if (ecWidget) {
          step4CheckEvents.push({ uuid: ecWidget.uuid, cmd: 'onCheck', data: { '': true } });
          inputApplied[ecId] = true;
        }
      }
      if (step4CheckEvents.length > 0) {
        logStderr(`[simulate] Paso 4a: Marcando estado de cuentas (${estadoCuentas.join(', ')})...`, jsonMode);
        await session.sendEvents(step4CheckEvents);
      }

      const dlgAcceptBtn = dlgCuentas ? findInScope(dlgCuentas.children, 'btAceptar') : undefined;
      if (dlgAcceptBtn) {
        logStderr('[simulate] Paso 4b: Pulsando btAceptar en winDlgEstadoDeCuentas...', jsonMode);
        await session.sendEvents([{ uuid: dlgAcceptBtn.uuid, cmd: 'onClick', data: {} }]);
      }

      enteredModelo200 = isEnteredModelo200(session.widgets);

      // Paso 5: Aplicar casillas de entrada dentro de Modelo 200
      if (inputData.casillas && Object.keys(inputData.casillas).length > 0) {
        for (const [rawCode, rawVal] of Object.entries(inputData.casillas)) {
          if (/^\d{5}$/.test(rawCode)) {
            let target = findCasillaInput(session.widgets, rawCode);
            if (!target && enteredModelo200) {
              await navigateToCasilla(session, rawCode, jsonMode);
              target = findCasillaInput(session.widgets, rawCode);
            }
            if (target) {
              const formatted =
                typeof rawVal === 'boolean' ? String(rawVal) : formatSpanishNumber(rawVal);
              logStderr(`[simulate] Escribiendo casilla ${rawCode} = ${formatted}`, jsonMode);
              await session.sendEvents([
                { uuid: target.uuid, cmd: 'onChange', data: { value: formatted } },
              ]);
              inputApplied[rawCode] = typeof rawVal === 'number' ? rawVal : formatted;
            } else {
              logStderr(`[simulate] Aviso: no se encontró input para casilla ${rawCode}`, jsonMode);
            }
          } else {
            const w = session.getWidgetById(rawCode);
            if (!w) continue;
            if (w.type === 'zul.wgt.Checkbox') {
              await session.sendEvents([
                { uuid: w.uuid, cmd: 'onCheck', data: { '': Boolean(rawVal) } },
              ]);
              inputApplied[rawCode] = Boolean(rawVal);
            } else {
              const strVal =
                typeof rawVal === 'number' ? formatSpanishNumber(rawVal) : String(rawVal);
              await session.sendEvents([
                { uuid: w.uuid, cmd: 'onChange', data: { value: strVal } },
              ]);
              inputApplied[rawCode] = rawVal;
            }
          }
        }
      }

      // Paso 6: Leer casillas de liquidación
      if (enteredModelo200 && readCasillas.length > 0) {
        const casillas: Record<string, number> = extractVisibleCasillas(session.widgets);
        for (const code of readCasillas) {
          if (code in casillas) continue;
          const navigated = await navigateToCasilla(session, code, jsonMode);
          if (!navigated) break;
          Object.assign(casillas, extractVisibleCasillas(session.widgets));
        }

        const result: Record<string, unknown> = {
          ok: true,
          simulator: 'sociedades-web-open',
          source_exercise: 2025,
          dtid: page.dtid,
          entered_modelo_200: enteredModelo200,
          input_applied: inputApplied,
          casillas,
          cached: false,
        };
        writeDiskCache(cacheDir, cacheKey, result);
        if (verbose) {
          result.widgets_summary = collectInteractiveSummary(session.widgets);
        }
        outputJson(result);
        return;
      }
    }
  }

  const casillas = extractVisibleCasillas(session.widgets);
  const result: Record<string, unknown> = {
    ok: true,
    simulator: 'sociedades-web-open',
    source_exercise: 2025,
    dtid: page.dtid,
    entered_modelo_200: enteredModelo200,
    input_applied: inputApplied,
    casillas,
    cached: false,
  };

  writeDiskCache(cacheDir, cacheKey, result);
  if (verbose) {
    result.widgets_summary = collectInteractiveSummary(session.widgets);
  }
  outputJson(result);
}

async function main(): Promise<void> {
  const [, , cmd, ...rest] = process.argv;
  const { positionals, flags } = parseFlags(rest);
  const jsonMode = Boolean(flags.json);

  try {
    if (cmd === 'inspect-html') {
      const target = positionals[0];
      if (!target) {
        throw new Error('Uso: cli.ts inspect-html <path> [--json]');
      }
      cmdInspectHtml(target, jsonMode);
    } else if (cmd === 'probe') {
      await cmdProbe(flags, jsonMode);
    } else if (cmd === 'simulate') {
      await cmdSimulate(flags, jsonMode);
    } else {
      process.stderr.write(
        'Uso:\n' +
          '  cli.ts inspect-html <path> [--json]\n' +
          '  cli.ts probe [--url URL] [--min-delay-ms 2000] [--json]\n' +
          '  cli.ts simulate [--boe PATH | --ses PATH | --input PATH] [--url URL] [--cache-dir PATH] [--min-delay-ms 2000] [--verbose] [--json]\n',
      );
      process.exitCode = 1;
    }
  } catch (err) {
    if (err instanceof ZkError) {
      if (jsonMode) {
        outputJson({
          ok: false,
          error: {
            code: err.code,
            message: err.message,
            status: err.status,
            url: err.url,
            snippet: err.snippet,
          },
        });
      } else {
        process.stderr.write(`[${err.code}] ${err.message}\n`);
      }
    } else {
      const message = err instanceof Error ? err.message : String(err);
      if (jsonMode) {
        outputJson({ ok: false, error: { code: 'UNKNOWN', message } });
      } else {
        process.stderr.write(`Error: ${message}\n`);
      }
    }
    process.exitCode = 1;
  }
}

main();
