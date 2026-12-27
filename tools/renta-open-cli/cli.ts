#!/usr/bin/env node
/**
 * Pure-HTTP CLI for AEAT Renta WEB Open 2025 (Modelo 100).
 *
 * Commands:
 *   inspect-html <path> [--json]
 *   probe [--url URL] [--min-delay-ms N] [--json]
 *   simulate [--ses PATH | --input PATH] [--url URL] [--cache-dir PATH] [--min-delay-ms N] [--json]
 */
import { readFileSync, writeFileSync } from 'node:fs';
import { basename } from 'node:path';
import {
  RENTA_TRABAJO_POPUPS,
  ZkError,
  ZkSession,
  computeCacheKey,
  findDatosResumenHtml,
  findCasillaPopupButton,
  findWidgets,
  formatSpanishNumber,
  inputChangeData,
  padCasillaCode,
  parseDatosResumenHtml,
  parseZkHtml,
  readDiskCache,
  summarizeWidgets,
  writeDiskCache,
  type ZkEvent,
  type ZkWidget,
} from './zk_client.ts';

const DEFAULT_RENTA_URL =
  'https://www2.agenciatributaria.gob.es/wlpl/PARE-RW25/OPEN/index.zul?TACCESO=COLAB&EJER=2025';

interface ParsedArgs {
  command?: string;
  positionals: string[];
  flags: Record<string, string | boolean>;
}

function parseArgs(argv: string[]): ParsedArgs {
  const positionals: string[] = [];
  const flags: Record<string, string | boolean> = {};
  let command: string | undefined;

  for (let i = 0; i < argv.length; i++) {
    const token = argv[i];
    if (token.startsWith('--')) {
      const name = token.slice(2);
      const next = argv[i + 1];
      if (next !== undefined && !next.startsWith('--')) {
        flags[name] = next;
        i++;
      } else {
        flags[name] = true;
      }
    } else if (!command) {
      command = token;
    } else {
      positionals.push(token);
    }
  }

  return { command, positionals, flags };
}

function printOutput(data: unknown, asJson: boolean, humanText: string): void {
  if (asJson) {
    process.stdout.write(`${JSON.stringify(data, null, 2)}\n`);
  } else {
    process.stdout.write(`${humanText}\n`);
  }
}

function logStderr(msg: string): void {
  process.stderr.write(`${msg}\n`);
}

function cmdInspectHtml(filePath: string, asJson: boolean): number {
  const html = readFileSync(filePath, 'utf8');
  const parsed = parseZkHtml(html);
  const summary = summarizeWidgets(parsed.widgets);

  const payload = {
    ok: true,
    file: filePath,
    title: parsed.title,
    dtid: parsed.dtid,
    zkauPath: parsed.zkauPath,
    contextPath: parsed.contextPath,
    requestPath: parsed.requestPath,
    rootUuid: parsed.rootUuid,
    widgets_summary: summary,
  };

  const lines = [
    `Title: ${parsed.title}`,
    `dtid: ${parsed.dtid ?? '(none)'}`,
    `zkauPath: ${parsed.zkauPath ?? '(none)'}`,
    `Widgets: ${summary.total} total`,
    `Buttons (${summary.buttons.length}): ${summary.buttons.map((b) => b.label ?? b.id ?? b.uuid).join(', ')}`,
    `Inputs (${summary.inputs.length}): ${summary.inputs.map((inp) => inp.id ?? inp.uuid).join(', ')}`,
    `Uploads (${summary.uploads.length}): ${summary.uploads.map((u) => `${u.id ?? u.uuid} (${u.upload ?? ''})`).join(', ')}`,
    `Radios (${summary.radios.length}): ${summary.radios.map((r) => `${r.id ?? r.uuid}:${r.label ?? ''}`).join(', ')}`,
  ];

  printOutput(payload, asJson, lines.join('\n'));
  return 0;
}

async function cmdProbe(url: string, minDelayMs: number, asJson: boolean): Promise<number> {
  const session = new ZkSession({ minDelayMs });
  logStderr(`[probe] GET ${url}`);
  const page = await session.open(url);
  const summary = summarizeWidgets(page.widgets);

  const hasNuevaDeclaracion = summary.key_labels.some((l) => /nueva declaraci/i.test(l.text)) ||
    summary.buttons.some((b) => /nueva declaraci/i.test(b.label ?? ''));
  const hasCargar = summary.key_labels.some((l) => /cargar/i.test(l.text)) ||
    summary.buttons.some((b) => /cargar/i.test(b.label ?? '')) ||
    summary.uploads.length > 0;
  const hasAceptar = summary.buttons.some((b) => b.id === 'botonAceptar' || /aceptar/i.test(b.label ?? ''));

  const payload = {
    ok: Boolean(page.dtid && page.zkauPath),
    simulator: 'renta-web-open',
    source_exercise: 2025,
    url: session.entryUrl ?? url,
    title: page.title,
    dtid: page.dtid,
    zkauPath: page.zkauPath,
    readiness: {
      has_dtid: Boolean(page.dtid),
      has_zkau: Boolean(page.zkauPath),
      has_nueva_declaracion: hasNuevaDeclaracion,
      has_cargar: hasCargar,
      has_aceptar: hasAceptar,
      upload_widgets: summary.uploads.length,
    },
    widgets_summary: summary,
  };

  const human = [
    `OK: ${payload.ok}`,
    `Title: ${page.title}`,
    `dtid: ${page.dtid ?? '(none)'}`,
    `zkauPath: ${page.zkauPath ?? '(none)'}`,
    `Widgets: ${summary.total}, buttons: ${summary.buttons.length}, inputs: ${summary.inputs.length}, uploads: ${summary.uploads.length}`,
  ].join('\n');

  printOutput(payload, asJson, human);
  return payload.ok ? 0 : 1;
}

interface DeclaranteInput {
  nif?: string;
  nombre?: string;
  ecivil?: string;
  fnac?: string;
  sexo?: 'H' | 'M';
  ccaa?: string;
}

interface SimulateInput {
  language?: 'esp' | 'cat' | 'gal' | 'val';
  individual?: boolean;
  declarante?: DeclaranteInput;
  conyuge?: { nif?: string; nombre?: string; fnac?: string; sexo?: 'H' | 'M'; ccaa?: string };
  hijo_menor?: { nombre?: string; nif?: string; fnac?: string; discapacidad?: string };
  descendiente_mayor?: { nombre?: string; nif?: string; fnac?: string; discapacidad?: string; volumen_rentas?: string };
  aportacion_plan_pensiones?: number | string;
  actividad_economica?: { tipo: string; epigrafe: string };
  casillas?: Record<string, number | string>;
  casilla_componentes?: Record<string, { retenciones?: number | string; gastos?: number | string }>;
  fields?: Record<string, string>;
  clicks?: string[];
  nif?: string;
  nombre?: string;
  ecivil?: string;
  fnac?: string;
  sexo?: 'H' | 'M';
  ccaa?: string;
}

async function configureBusinessActivity(
  session: ZkSession,
  activity: NonNullable<SimulateInput['actividad_economica']>,
): Promise<boolean> {
  const code = '0180';
  let popupBtn = findCasillaPopupButton(session.widgets, code);
  if (!popupBtn) {
    const searchTrigger = findWidgets(session.widgets, (w) => w.props.id === 'btnBuscarCasillaRes')[0] ??
      findWidgets(session.widgets, (w) => w.props.id === 'btnBuscarCasilla')[0] ??
      findWidgets(session.widgets, (w) => w.type === 'zul.wgt.Button' && typeof w.props.label === 'string' && /buscar casilla/i.test(w.props.label))[0];
    if (!searchTrigger) return false;
    await session.sendEvents([{ uuid: searchTrigger.uuid, cmd: 'onClick', data: {} }]);
    const searchInput = findWidgets(session.widgets, (w) => w.props.id === 'tbNumCasilla')[0];
    const searchButton = findWidgets(session.widgets, (w) => w.props.id === 'btSearchCasilla')[0];
    if (!searchInput || !searchButton) return false;
    await session.sendEvents([{ uuid: searchInput.uuid, cmd: 'onChange', data: { value: code, start: code.length } }]);
    await session.sendEvents([{ uuid: searchButton.uuid, cmd: 'onClick', data: {} }]);
    const goPage = findWidgets(session.widgets, (w) => w.props.id === 'btAceptar')[0];
    if (!goPage) return false;
    await session.sendEvents([{ uuid: goPage.uuid, cmd: 'onClick', data: {} }]);
    popupBtn = findCasillaPopupButton(session.widgets, code);
  }
  if (!popupBtn) return false;

  logStderr(`[simulate] opening activity setup for casilla 0180 (${popupBtn.uuid})`);
  await session.sendEvents([{ uuid: popupBtn.uuid, cmd: 'onClick', data: {} }]);
  const combo = findWidgets(session.widgets, (w) => w.props.id === 'castact')[0];
  if (!combo) return false;
  const item = findComboItem(combo, activity.tipo);
  if (!item) return false;
  const label = String(item.props.label ?? activity.tipo);
  await session.sendEvents([
    { uuid: combo.uuid, cmd: 'onChange', data: { value: label, start: label.length } },
    { uuid: combo.uuid, cmd: 'onSelect', data: { items: [item.uuid], reference: item.uuid } },
  ]);
  const epigrafe = findWidgets(session.widgets, (w) => w.props.id === 'casclave')[0];
  if (!epigrafe) return false;
  await session.sendEvents([{ uuid: epigrafe.uuid, cmd: 'onChange', data: { value: activity.epigrafe, start: activity.epigrafe.length } }]);
  const descriptionList = findWidgets(session.widgets, (w) => w.props.id === 'lbdescripcion')[0];
  const matchingDescription = descriptionList && findWidgets(
    [descriptionList],
    (widget) => widget.type === 'zul.sel.Listitem' && JSON.stringify(widget).includes(activity.epigrafe),
  )[0];
  if (!descriptionList || !matchingDescription) return false;
  await session.sendEvents([{
    uuid: descriptionList.uuid,
    cmd: 'onSelect',
    data: { items: [matchingDescription.uuid], reference: matchingDescription.uuid },
  }]);
  const accept = findWidgets(session.widgets, (w) => w.props.id === 'btAceptar')[0];
  if (!accept) return false;
  await session.sendEvents([{ uuid: accept.uuid, cmd: 'onClick', data: {} }]);
  const modality = findWidgets(session.widgets, (w) => w.props.id === 'xxxe1med')[0];
  const simplified = modality && findComboItem(modality, 'S');
  if (!modality || !simplified) return false;
  await session.sendEvents([
    { uuid: modality.uuid, cmd: 'onChange', data: { value: 'S', start: 1 } },
    { uuid: modality.uuid, cmd: 'onSelect', data: { items: [simplified.uuid], reference: simplified.uuid } },
  ]);
  return true;
}

function normalizeLabel(value: string): string {
  return value
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toUpperCase()
    .trim();
}

function findComboItem(combo: ZkWidget, desired: string): ZkWidget | undefined {
  const target = normalizeLabel(desired);
  const items = combo.children.filter(
    (c) => c.type === 'zul.inp.Comboitem' && typeof c.props.label === 'string' && c.props.label.trim().length > 0,
  );
  return (
    items.find((c) => normalizeLabel(String(c.props.label)) === target) ??
    items.find((c) => normalizeLabel(String(c.props.label)).includes(target))
  );
}

function findModalWindows(widgets: ZkWidget[]): ZkWidget[] {
  return findWidgets(widgets, (w) => w.type === 'zul.wnd.Window' && w.props.visible !== false);
}

const RENTA_MODAL_FIELD_HINTS: Record<string, RegExp> = {
  '0465': /0465|aportaciones?.*planes?.*pensiones|planes?.*pensiones/i,
  '0003': /TPDIN|\[0003\]|dinerarias/i,
  '0013': /TPGSS|\[0013\]|seguridad social/i,
  '0014': /TPSIN|\[0014\]|sindicatos/i,
  '0015': /TPCP|\[0015\]|colegios/i,
  '0016': /TPGDJ|\[0016\]|defensa jur/i,
};

function findEditableModalInput(modal: ZkWidget, code?: string): ZkWidget | undefined {
  const editables = findWidgets(
    [modal],
    (w) =>
      (w.type === 'zul.inp.Textbox' ||
        w.type === 'zul.inp.Decimalbox' ||
        w.type === 'zul.inp.Intbox') &&
      w.props.readonly !== true &&
      w.props.disabled !== true &&
      w.props.visible !== false,
  );
  if (code) {
    const hint = RENTA_MODAL_FIELD_HINTS[code];
    const matched = editables.find((w) => {
      const hay = `${String(w.props.id ?? '')} ${String(w.props.tooltiptext ?? '')} ${String(w.props.name ?? '')}`;
      return (hint && hint.test(hay)) || hay.includes(code);
    });
    if (matched) return matched;
  }
  return editables[0];
}

function findModalAcceptButton(modal: ZkWidget): ZkWidget | undefined {
  return findWidgets(
    [modal],
    (w) =>
      w.type === 'zul.wgt.Button' &&
      ((typeof w.props.label === 'string' && /^aceptar$/i.test(w.props.label.trim())) ||
        (typeof w.props.id === 'string' && /aceptar/i.test(w.props.id))),
  )[0];
}

function findMissingWithholdingContinueButton(widgets: ZkWidget[]): ZkWidget | undefined {
  const warningVisible = findWidgets(widgets, (widget) =>
    typeof widget.props.value === 'string' && /rendimiento.*retenciones|importe de las retenciones|si le han efectuado retenciones/i.test(widget.props.value),
  ).length > 0;
  if (!warningVisible) return undefined;
  return findWidgets(
    widgets,
    (widget) => widget.type === 'zul.wgt.Button' && typeof widget.props.label === 'string' && /^continuar$/i.test(widget.props.label.trim()),
  )[0];
}

async function applyCasillas(
  session: ZkSession,
  casillasInput: Record<string, number | string>,
  componentInput: SimulateInput['casilla_componentes'] = {},
): Promise<Record<string, number | string>> {
  const applied: Record<string, number | string> = {};

  for (const [rawCode, rawValue] of Object.entries(casillasInput)) {
    const code = padCasillaCode(rawCode);
    const formatted = formatSpanishNumber(rawValue);

    const popupIdEarly = RENTA_TRABAJO_POPUPS[code];
    const popupEarly = (popupIdEarly ? findWidgets(session.widgets, (w) => w.props.id === popupIdEarly)[0] : undefined) ??
      findCasillaPopupButton(session.widgets, code);
    const usablePopupEarly = code !== '0180' && popupEarly?.props.id === 'botonIAE' ? undefined : popupEarly;
    const alreadyOnPage =
      (popupIdEarly && findWidgets(session.widgets, (w) => w.props.id === popupIdEarly).length > 0) ||
      Boolean(usablePopupEarly) ||
      findWidgets(
        session.widgets,
        (w) =>
          (w.type === 'zul.inp.Textbox' || w.type === 'zul.inp.Decimalbox' || w.type === 'zul.inp.Intbox') &&
          w.props.readonly !== true &&
          w.props.disabled !== true &&
          ((typeof w.props.id === 'string' && w.props.id.includes(code)) ||
            (typeof w.props.tooltiptext === 'string' && w.props.tooltiptext.includes(`[${code}]`))),
      ).length > 0;

    if (!alreadyOnPage) {
      // 1. Open casilla search dialog
      const searchTrigger =
        findWidgets(session.widgets, (w) => w.props.id === 'btnBuscarCasillaRes')[0] ??
        findWidgets(session.widgets, (w) => w.props.id === 'btBuscarCasilla')[0] ??
        findWidgets(session.widgets, (w) => w.type === 'zul.wgt.Button' && typeof w.props.label === 'string' && /buscar casilla/i.test(w.props.label))[0];
      if (!searchTrigger) {
        logStderr(`[simulate] warning: search casilla button not found for ${code}`);
        continue;
      }
      logStderr(`[simulate] opening casilla search for ${code} via ${String(searchTrigger.props.id)} (${searchTrigger.uuid})`);
      await session.sendEvents([{ uuid: searchTrigger.uuid, cmd: 'onClick', data: {} }]);

      // 2. Enter casilla code, search, and go to page
      const tbNumCasilla = findWidgets(session.widgets, (w) => w.props.id === 'tbNumCasilla')[0];
      const btSearchCasilla = findWidgets(session.widgets, (w) => w.props.id === 'btSearchCasilla')[0];
      if (!tbNumCasilla || !btSearchCasilla) {
        logStderr(`[simulate] warning: casilla dialog widgets missing for ${code}`);
        continue;
      }
      await session.sendEvents([
        { uuid: tbNumCasilla.uuid, cmd: 'onChange', data: { value: code, start: code.length } },
      ]);
      await session.sendEvents([{ uuid: btSearchCasilla.uuid, cmd: 'onClick', data: {} }]);

      const btGoPage =
        findWidgets(session.widgets, (w) => w.props.id === 'btAceptar')[0] ??
        findWidgets(
          session.widgets,
          (w) =>
            w.type === 'zul.wgt.Button' &&
            typeof w.props.label === 'string' &&
            /ir a la p[aá]gina/i.test(w.props.label),
        )[0];
      if (!btGoPage) {
        logStderr(`[simulate] warning: 'Ir a la página' button not found for ${code}`);
        continue;
      }
      logStderr(`[simulate] navigating to page for casilla ${code} (${btGoPage.uuid})`);
      await session.sendEvents([{ uuid: btGoPage.uuid, cmd: 'onClick', data: {} }]);
    } else {
      logStderr(`[simulate] casilla ${code} already visible on current page`);
    }

    // 3. Edit casilla via known popup button or direct input
    const popupId = RENTA_TRABAJO_POPUPS[code];
    const popupCandidate = (popupId ? findWidgets(session.widgets, (w) => w.props.id === popupId)[0] : undefined) ??
      findCasillaPopupButton(session.widgets, code);
    // RWO's botonIAE opens activity registration; it is not an editor for other boxes.
    const popupBtn = code !== '0180' && popupCandidate?.props.id === 'botonIAE' ? undefined : popupCandidate;

    if (popupBtn) {
      const existingWindowUuids = new Set(findModalWindows(session.widgets).map((w) => w.uuid));
      logStderr(`[simulate] opening popup ${String(popupBtn.props.id ?? popupBtn.props.label ?? popupId)} (${popupBtn.uuid}) for casilla ${code}`);
      await session.sendEvents([{ uuid: popupBtn.uuid, cmd: 'onClick', data: {} }]);

      const windows = findModalWindows(session.widgets);
      const modal =
        windows.find((w) => !existingWindowUuids.has(w.uuid)) ??
        windows[windows.length - 1];
      if (!modal) {
        logStderr(`[simulate] warning: modal window did not open for ${code}`);
        continue;
      }

      const modalInput = findEditableModalInput(modal, code);
      if (!modalInput) {
        logStderr(`[simulate] warning: editable input not found in modal for ${code}`);
        continue;
      }
      logStderr(`[simulate] setting casilla ${code} = ${formatted} in ${modalInput.uuid}`);
      await session.sendEvents([
        { uuid: modalInput.uuid, cmd: 'onChange', data: { value: formatted, start: formatted.length } },
      ]);

      const components = componentInput?.[code];
      const inputId = typeof modalInput.props.id === 'string' ? modalInput.props.id : '';
      const inputSuffix = inputId.match(/^IMP1D(.+)$/)?.[1];
      if (components && inputSuffix) {
        const componentEvents: ZkEvent[] = [];
        for (const [component, index] of [['retenciones', '2'], ['gastos', '3']] as const) {
          const value = components[component];
          if (value === undefined) continue;
          const target = findWidgets(session.widgets, (widget) => widget.props.id === `IMP${index}D${inputSuffix}`)[0];
          if (!target) {
            logStderr(`[simulate] warning: ${component} field not found for casilla ${code}`);
            continue;
          }
          const componentFormatted = formatSpanishNumber(value);
          componentEvents.push({
            uuid: target.uuid,
            cmd: 'onChange',
            data: { value: componentFormatted, start: componentFormatted.length },
          });
        }
        if (componentEvents.length > 0) await session.sendEvents(componentEvents);
      }
      if (components?.retenciones !== undefined && code === '0171') {
        const withholdingInput = findWidgets(session.widgets, (widget) => widget.props.id === 'RETENED')[0];
        if (withholdingInput) {
          const value = formatSpanishNumber(components.retenciones);
          await session.sendEvents([{
            uuid: withholdingInput.uuid,
            cmd: 'onChange',
            data: { value, start: value.length },
          }]);
        } else {
          logStderr('[simulate] warning: professional withholding field not found for casilla 0171');
        }
      }

      const acceptBtn = findModalAcceptButton(modal);
      if (acceptBtn) {
        await session.sendEvents([{ uuid: acceptBtn.uuid, cmd: 'onClick', data: {} }]);
      } else {
        logStderr(`[simulate] warning: modal Aceptar button not found for ${code}`);
      }
      const continueAfterWithholdingWarning = findMissingWithholdingContinueButton(session.widgets);
      if (continueAfterWithholdingWarning) {
        logStderr(`[simulate] continuing after RWO's missing-withholding warning for casilla ${code}`);
        await session.sendEvents([{ uuid: continueAfterWithholdingWarning.uuid, cmd: 'onClick', data: {} }]);
      }
      applied[code] = rawValue;
      continue;
    }

    // Fallback: direct Textbox/Decimalbox/Intbox matching casilla code in id or tooltiptext
    const codePattern = new RegExp(`(?:^|\\D)${code}(?:\\D|$)`);
    const directInput = findWidgets(
      session.widgets,
      (w) =>
        (w.type === 'zul.inp.Textbox' ||
          w.type === 'zul.inp.Decimalbox' ||
          w.type === 'zul.inp.Intbox') &&
        w.props.readonly !== true &&
        w.props.disabled !== true &&
        ((typeof w.props.id === 'string' && codePattern.test(w.props.id)) ||
          (typeof w.props.tooltiptext === 'string' && codePattern.test(w.props.tooltiptext))),
    )[0];

    if (directInput) {
      logStderr(`[simulate] setting direct casilla ${code} = ${formatted} in ${directInput.uuid}`);
      await session.sendEvents([
        { uuid: directInput.uuid, cmd: 'onChange', data: { value: formatted, start: formatted.length } },
      ]);
      applied[code] = rawValue;
    } else {
      logStderr(`[simulate] warning: no popup or direct input found for casilla ${code}`);
    }
  }

  // 4. Refresh Resumen view
  const btnResumen =
    findWidgets(session.widgets, (w) => w.props.id === 'btnResumen' || w.props.id === 'btResumen')[0] ??
    findWidgets(
      session.widgets,
      (w) =>
        w.type === 'zul.wgt.Button' &&
        typeof w.props.label === 'string' &&
        /resumen/i.test(w.props.label),
    )[0];
  if (btnResumen) {
    logStderr(`[simulate] refreshing Resumen (${btnResumen.uuid})`);
    await session.sendEvents([{ uuid: btnResumen.uuid, cmd: 'onClick', data: {} }]);
  } else {
    logStderr('[simulate] warning: Resumen button not found after editing casillas');
  }

  return applied;
}

async function cmdSimulate(flags: Record<string, string | boolean>, asJson: boolean): Promise<number> {
  const url = typeof flags.url === 'string' ? flags.url : DEFAULT_RENTA_URL;
  const sesPath = typeof flags.ses === 'string' ? flags.ses : undefined;
  const inputPath = typeof flags.input === 'string' ? flags.input : undefined;
  const cacheDir = typeof flags['cache-dir'] === 'string' ? flags['cache-dir'] : undefined;
  const verbose = Boolean(flags.verbose);
  const minDelayMs =
    typeof flags['min-delay-ms'] === 'string' ? Number(flags['min-delay-ms']) : 2000;

  let inputData: SimulateInput = {};
  if (inputPath) {
    inputData = JSON.parse(readFileSync(inputPath, 'utf8')) as SimulateInput;
  }

  let sesContent: Buffer | undefined;
  let sesSha256: string | undefined;
  if (sesPath) {
    sesContent = readFileSync(sesPath);
    sesSha256 = computeCacheKey({ ses_base64: sesContent.toString('base64') });
  }

  const cacheKey = computeCacheKey({
    url,
    source_exercise: 2025,
    input: inputData,
    ses_sha256: sesSha256 ?? null,
  });

  if (cacheDir) {
    const cached = readDiskCache<Record<string, unknown>>(cacheDir, cacheKey);
    if (cached) {
      logStderr(`[simulate] cache hit (${cacheKey.slice(0, 12)})`);
      const out = { ...cached, cached: true };
      printOutput(out, asJson, `Cached result for ${cacheKey.slice(0, 12)}`);
      return 0;
    }
  }

  const session = new ZkSession({ minDelayMs, cacheDir });
  logStderr(`[simulate] opening ${url}`);
  const page = await session.open(url);

  // Select language radio if specified
  if (inputData.language) {
    const langId = `casrw_${inputData.language}`;
    const langRadio = findWidgets(session.widgets, (w) => w.props.id === langId)[0];
    if (langRadio) {
      logStderr(`[simulate] selecting language ${langId} (${langRadio.uuid})`);
      await session.sendEvents([
        { uuid: langRadio.uuid, cmd: 'onCheck', data: { '': true } },
      ]);
    }
  }

  // Toggle individual checkbox if specified
  if (typeof inputData.individual === 'boolean') {
    const indv = findWidgets(session.widgets, (w) => w.props.id === 'indv')[0];
    if (indv) {
      logStderr(`[simulate] setting indv=${inputData.individual} (${indv.uuid})`);
      await session.sendEvents([
        { uuid: indv.uuid, cmd: 'onCheck', data: { '': inputData.individual } },
      ]);
    }
  } else if (inputData.conyuge) {
    const indv = findWidgets(session.widgets, (w) => w.props.id === 'indv')[0];
    if (indv) {
      await session.sendEvents([{ uuid: indv.uuid, cmd: 'onCheck', data: { '': false } }]);
    }
  }

  const inputApplied: Record<string, unknown> = {};

  if (sesPath && sesContent) {
    // Upload .ses file if provided
    const uploader = findWidgets(
      session.widgets,
      (w) => typeof w.props.upload === 'string' || w.type === 'zul.wgt.Fileupload',
    )[0];
    if (!uploader) {
      throw new ZkError('STATE_ERROR', 'No upload widget found in Renta WEB Open page');
    }
    logStderr(`[simulate] uploading ${basename(sesPath)} via ${uploader.uuid}`);
    await session.uploadFile(uploader.uuid, basename(sesPath), sesContent);
    inputApplied.ses = basename(sesPath);
  } else {
    // 3-step sequential declarante submission verified against live AEAT Renta WEB Open 2025
    const decl: DeclaranteInput = {
      nif: inputData.declarante?.nif ?? inputData.nif ?? '12345678Z',
      nombre: inputData.declarante?.nombre ?? inputData.nombre ?? 'PRUEBA QUOD',
      ecivil: inputData.declarante?.ecivil ?? inputData.ecivil ?? (inputData.conyuge ? 'CASADO/A' : 'SOLTERO/A'),
      fnac: inputData.declarante?.fnac ?? inputData.fnac ?? '01/01/1990',
      sexo: inputData.declarante?.sexo ?? inputData.sexo ?? 'H',
      ccaa: inputData.declarante?.ccaa ?? inputData.ccaa ?? 'MADRID',
    };

    // Step A: onClick on btDecVacia ("Nueva declaración")
    const btDecVacia = findWidgets(session.widgets, (w) => w.props.id === 'btDecVacia')[0];
    if (btDecVacia) {
      logStderr(`[simulate] Step A: clicking btDecVacia (${btDecVacia.uuid})`);
      await session.sendEvents([{ uuid: btDecVacia.uuid, cmd: 'onClick', data: {} }]);
    }

    // Step B: declarante and available family fields on the initial ZK form.
    const stepBEvents: ZkEvent[] = [];
    const nifWidget = findWidgets(session.widgets, (w) => w.props.id === 'DF_NIF_D')[0];
    if (nifWidget && decl.nif) {
      stepBEvents.push({
        uuid: nifWidget.uuid,
        cmd: 'onChange',
        data: { value: decl.nif, start: decl.nif.length },
      });
    }

    const nombreWidget = findWidgets(session.widgets, (w) => w.props.id === 'DP_APENOM_D')[0];
    if (nombreWidget && decl.nombre) {
      stepBEvents.push({
        uuid: nombreWidget.uuid,
        cmd: 'onChange',
        data: { value: decl.nombre, start: decl.nombre.length },
      });
    }

    const ecivilWidget = findWidgets(session.widgets, (w) => w.props.id === 'ecivil')[0];
    if (ecivilWidget && decl.ecivil) {
      const item = findComboItem(ecivilWidget, decl.ecivil);
      const itemLabel = typeof item?.props.label === 'string' ? item.props.label : decl.ecivil;
      stepBEvents.push({
        uuid: ecivilWidget.uuid,
        cmd: 'onChange',
        data: { value: itemLabel, start: itemLabel.length },
      });
      if (item) {
        stepBEvents.push({
          uuid: ecivilWidget.uuid,
          cmd: 'onSelect',
          data: { items: [item.uuid], reference: item.uuid },
        });
      }
    }

    const fnacWidget = findWidgets(session.widgets, (w) => w.props.id === 'DPFNAC_D')[0];
    if (fnacWidget && decl.fnac) {
      stepBEvents.push({
        uuid: fnacWidget.uuid,
        cmd: 'onChange',
        data: { value: decl.fnac, rawValue: decl.fnac, start: decl.fnac.length },
      });
    }

    const sexoId = decl.sexo === 'M' ? 'casmujer_d' : 'cashombre_d';
    const sexoWidget = findWidgets(session.widgets, (w) => w.props.id === sexoId)[0];
    if (sexoWidget) {
      stepBEvents.push({
        uuid: sexoWidget.uuid,
        cmd: 'onCheck',
        data: { '': true },
      });
    }

    const ccaaWidget = findWidgets(session.widgets, (w) => w.props.id === 'cad_d')[0];
    if (ccaaWidget && decl.ccaa) {
      const item = findComboItem(ccaaWidget, decl.ccaa);
      const itemLabel = typeof item?.props.label === 'string' ? item.props.label : decl.ccaa;
      stepBEvents.push({
        uuid: ccaaWidget.uuid,
        cmd: 'onChange',
        data: { value: itemLabel, start: itemLabel.length },
      });
      if (item) {
        stepBEvents.push({
          uuid: ccaaWidget.uuid,
          cmd: 'onSelect',
          data: { items: [item.uuid], reference: item.uuid },
        });
      }
    }

    const familyInputs: Array<[string | undefined, string | undefined]> = [
      [inputData.conyuge?.nif, 'DPNIF_C'],
      [inputData.conyuge?.nombre, 'DP_APENOM_C'],
      [inputData.conyuge?.fnac, 'DPFNAC_C'],
      [inputData.hijo_menor?.nombre, 'NOMHMEN'],
      [inputData.hijo_menor?.nif, 'NIFHMEN'],
      [inputData.hijo_menor?.fnac, 'FNACHMEN'],
      [inputData.hijo_menor?.discapacidad, 'MINUSHMEN'],
      [inputData.descendiente_mayor?.nombre, 'NOMHMAY'],
      [inputData.descendiente_mayor?.nif, 'NIFHMAY'],
      [inputData.descendiente_mayor?.fnac, 'FNACHMAY'],
      [inputData.descendiente_mayor?.discapacidad, 'MINUSHMAY'],
      [inputData.descendiente_mayor?.volumen_rentas, 'VOLRENHMAY'],
    ];
    for (const [value, id] of familyInputs) {
      if (value === undefined) continue;
      const widget = findWidgets(session.widgets, (w) => w.props.id === id)[0];
      if (!widget) {
        logStderr(`[simulate] warning: family field widget '${id}' not found`);
        continue;
      }
      stepBEvents.push({
        uuid: widget.uuid,
        cmd: 'onChange',
        data: inputChangeData(value, id === 'DPFNAC_C'),
      });
    }
    if (inputData.conyuge?.sexo) {
      const spouseSexId = inputData.conyuge.sexo === 'M' ? 'casmujer_c' : 'cashombre_c';
      const spouseSex = findWidgets(session.widgets, (w) => w.props.id === spouseSexId)[0];
      if (spouseSex) stepBEvents.push({ uuid: spouseSex.uuid, cmd: 'onCheck', data: { '': true } });
    }
    if (inputData.conyuge?.ccaa) {
      const spouseCcaa = findWidgets(session.widgets, (w) => w.props.id === 'cad_c')[0];
      const item = spouseCcaa ? findComboItem(spouseCcaa, inputData.conyuge.ccaa) : undefined;
      const itemLabel = typeof item?.props.label === 'string' ? item.props.label : inputData.conyuge.ccaa;
      if (spouseCcaa) {
        stepBEvents.push({
          uuid: spouseCcaa.uuid,
          cmd: 'onChange',
          data: { value: itemLabel, start: itemLabel.length },
        });
        if (item) {
          stepBEvents.push({
            uuid: spouseCcaa.uuid,
            cmd: 'onSelect',
            data: { items: [item.uuid], reference: item.uuid },
          });
        }
      }
    }

    if (stepBEvents.length > 0) {
      logStderr(`[simulate] Step B: sending ${stepBEvents.length} declarante events`);
      await session.sendEvents(stepBEvents);
    }

    inputApplied.declarante = decl;
    if (inputData.conyuge || inputData.hijo_menor || inputData.descendiente_mayor) {
      inputApplied.familia = {
        ...(inputData.conyuge ? { conyuge: inputData.conyuge } : {}),
        ...(inputData.hijo_menor ? { hijo_menor: inputData.hijo_menor } : {}),
        ...(inputData.descendiente_mayor ? { descendiente_mayor: inputData.descendiente_mayor } : {}),
      };
    }

    // Step C: separate onClick on botonAceptar
    const botonAceptar = findWidgets(session.widgets, (w) => w.props.id === 'botonAceptar')[0];
    if (botonAceptar) {
      logStderr(`[simulate] Step C: clicking botonAceptar (${botonAceptar.uuid})`);
      await session.sendEvents([{ uuid: botonAceptar.uuid, cmd: 'onClick', data: {} }]);
    }
  }

  if (inputData.actividad_economica) {
    const configured = await configureBusinessActivity(session, inputData.actividad_economica);
    inputApplied.actividad_economica = inputData.actividad_economica;
    inputApplied.actividad_economica_configurada = configured;
    if (!configured) logStderr('[simulate] warning: business activity setup was incomplete');
  }

  // Fill any extra fields by widget id; activity fields only exist after activity setup.
  if (inputData.fields && Object.keys(inputData.fields).length > 0) {
    const events: ZkEvent[] = [];
    for (const [id, value] of Object.entries(inputData.fields)) {
      const target = findWidgets(session.widgets, (w) => w.props.id === id)[0];
      if (!target) {
        logStderr(`[simulate] warning: widget id '${id}' not found`);
        continue;
      }
      events.push({
        uuid: target.uuid,
        cmd: 'onChange',
        data: { value, start: value.length },
      });
    }
    if (events.length > 0) {
      logStderr(`[simulate] sending ${events.length} extra field updates`);
      await session.sendEvents(events);
    }
  }

  // Click any extra requested buttons
  for (const targetIdOrLabel of inputData.clicks ?? []) {
    const btn = findWidgets(
      session.widgets,
      (w) =>
        w.type === 'zul.wgt.Button' &&
        (w.props.id === targetIdOrLabel ||
          (typeof w.props.label === 'string' && w.props.label.toLowerCase() === targetIdOrLabel.toLowerCase())),
    )[0];
    if (btn) {
      logStderr(`[simulate] clicking ${targetIdOrLabel} (${btn.uuid})`);
      await session.sendEvents([{ uuid: btn.uuid, cmd: 'onClick', data: {} }]);
    } else {
      logStderr(`[simulate] warning: button '${targetIdOrLabel}' not found`);
    }
  }

  // Navigate to and edit input casillas if provided
  const requestedCasillas = { ...(inputData.casillas ?? {}) };
  if (inputData.actividad_economica && requestedCasillas['0180'] !== undefined) {
    logStderr('[simulate] warning: ignoring casilla 0180 because it is a calculated total; set activity income in its component casillas');
    delete requestedCasillas['0180'];
  }
  if (inputData.aportacion_plan_pensiones !== undefined) {
    requestedCasillas['0465'] = inputData.aportacion_plan_pensiones;
    inputApplied.aportacion_plan_pensiones = inputData.aportacion_plan_pensiones;
  }
  if (Object.keys(requestedCasillas).length > 0) {
    inputApplied.casillas = await applyCasillas(session, requestedCasillas, inputData.casilla_componentes);
    if (inputData.casilla_componentes) inputApplied.casilla_componentes = inputData.casilla_componentes;
  }

  const resumenHtml = findDatosResumenHtml(session.widgets);
  const { resumen, casillas } = resumenHtml
    ? parseDatosResumenHtml(resumenHtml)
    : { resumen: {}, casillas: {} };

  const result: Record<string, unknown> = {
    ok: true,
    simulator: 'renta-web-open',
    source_exercise: 2025,
    dtid: session.dtid ?? page.dtid,
    input_applied: inputApplied,
    resumen,
    casillas,
    cached: false,
  };

  if (verbose) {
    result.zkauPath = session.zkauPath ?? page.zkauPath;
    result.widgets_summary = summarizeWidgets(session.widgets);
  }

  if (cacheDir) {
    writeDiskCache(cacheDir, cacheKey, result);
  }
  if (typeof flags['trace-file'] === 'string') {
    writeFileSync(flags['trace-file'], `${JSON.stringify({
      endpoint_url: url,
      minimum_delay_ms: minDelayMs,
      requests: session.requestTrace,
    }, null, 2)}\n`, 'utf8');
  }

  const human = [
    `OK: true (cached: false)`,
    `dtid: ${String(result.dtid)}`,
    `Resumen items: ${Object.keys(resumen).length}`,
    `Casillas extracted: ${Object.keys(casillas).length}`,
  ].join('\n');

  printOutput(result, asJson, human);
  return 0;
}

async function main(): Promise<void> {
  const { command, positionals, flags } = parseArgs(process.argv.slice(2));
  const asJson = Boolean(flags.json);

  try {
    if (command === 'inspect-html') {
      const target = positionals[0];
      if (!target) {
        throw new Error('Usage: inspect-html <path> [--json]');
      }
      process.exitCode = cmdInspectHtml(target, asJson);
      return;
    }

    if (command === 'probe') {
      const url = typeof flags.url === 'string' ? flags.url : DEFAULT_RENTA_URL;
      const minDelayMs =
        typeof flags['min-delay-ms'] === 'string' ? Number(flags['min-delay-ms']) : 2000;
      process.exitCode = await cmdProbe(url, minDelayMs, asJson);
      return;
    }

    if (command === 'simulate') {
      process.exitCode = await cmdSimulate(flags, asJson);
      return;
    }

    logStderr(
      'Usage:\n' +
        '  cli.ts inspect-html <path> [--json]\n' +
        '  cli.ts probe [--url URL] [--min-delay-ms 2000] [--json]\n' +
        '  cli.ts simulate [--ses PATH | --input PATH] [--url URL] [--cache-dir PATH] [--min-delay-ms 2000] [--verbose] [--json]',
    );
    process.exitCode = 1;
  } catch (err) {
    const payload =
      err instanceof ZkError
        ? { ok: false, error: err.code, message: err.message, status: err.status }
        : { ok: false, error: 'ERROR', message: err instanceof Error ? err.message : String(err) };
    if (asJson) {
      process.stdout.write(`${JSON.stringify(payload, null, 2)}\n`);
    } else {
      logStderr(`Error [${payload.error}]: ${payload.message}`);
    }
    process.exitCode = 1;
  }
}

await main();
