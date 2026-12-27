/**
 * Pure-HTTP ZK AU client for AEAT Renta WEB Open 2025 (Modelo 100).
 * Zero external dependencies — runs directly on Node 26 ESM TypeScript.
 */
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

export interface ZkWidget {
  type: string;
  uuid: string;
  props: Record<string, unknown>;
  children: ZkWidget[];
  parentUuid?: string;
  mold?: string;
}

export interface ParsedZkPage {
  title: string;
  dtid: string | null;
  zkauPath: string | null;
  contextPath: string | null;
  requestPath: string | null;
  rootUuid: string | null;
  widgets: ZkWidget[];
}

export interface ZkEvent {
  uuid: string;
  cmd: string;
  data?: Record<string, unknown>;
}

export interface ZkAuCommand {
  0: string;
  1: unknown[];
}

export interface ZkAuResponse {
  rs?: ZkAuCommand[];
  rid?: number;
  [key: string]: unknown;
}

export type ZkErrorCode =
  | 'HTTP_ERROR'
  | 'RATE_LIMIT'
  | 'AEAT_9003'
  | 'CAPTCHA'
  | 'PARSE_ERROR'
  | 'NETWORK_ERROR'
  | 'STATE_ERROR';

export class ZkError extends Error {
  readonly code: ZkErrorCode;
  readonly status?: number;
  readonly details?: unknown;

  constructor(code: ZkErrorCode, message: string, status?: number, details?: unknown) {
    super(message);
    this.name = 'ZkError';
    this.code = code;
    this.status = status;
    this.details = details;
  }
}

export interface ZkTextNode {
  uuid: string;
  id?: string;
  type: string;
  attr: 'value' | 'label' | 'tooltiptext';
  text: string;
}

export interface ZkWidgetSummary {
  total: number;
  by_type: Record<string, number>;
  buttons: Array<{ uuid: string; id?: string; label?: string; tooltiptext?: string; upload?: string }>;
  inputs: Array<{ uuid: string; id?: string; type: string; value?: unknown; tooltiptext?: string; maxlength?: unknown }>;
  radios: Array<{ uuid: string; id?: string; label?: string; checked?: boolean }>;
  checkboxes: Array<{ uuid: string; id?: string; tooltiptext?: string; checked?: boolean }>;
  uploads: Array<{ uuid: string; id?: string; label?: string; upload?: string }>;
  key_labels: Array<{ uuid: string; id?: string; text: string }>;
}

export interface ZkSessionOptions {
  minDelayMs?: number;
  cacheDir?: string;
  fetchImpl?: typeof fetch;
  userAgent?: string;
  timeoutMs?: number;
}

export interface ZkRecordedRequest {
  method: 'GET' | 'POST';
  url: string;
  request_body?: string;
  status: number;
  response_body: string;
}

const DEFAULT_USER_AGENT =
  'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';

// ---------------------------------------------------------------------------
// Minimal HTML entity decoding
// ---------------------------------------------------------------------------

function decodeHtmlEntities(input: string): string {
  return input
    .replace(/&nbsp;/gi, ' ')
    .replace(/&aacute;/g, 'á')
    .replace(/&Aacute;/g, 'Á')
    .replace(/&eacute;/g, 'é')
    .replace(/&Eacute;/g, 'É')
    .replace(/&iacute;/g, 'í')
    .replace(/&Iacute;/g, 'Í')
    .replace(/&oacute;/g, 'ó')
    .replace(/&Oacute;/g, 'Ó')
    .replace(/&uacute;/g, 'ú')
    .replace(/&Uacute;/g, 'Ú')
    .replace(/&ntilde;/g, 'ñ')
    .replace(/&Ntilde;/g, 'Ñ')
    .replace(/&uuml;/g, 'ü')
    .replace(/&Uuml;/g, 'Ü')
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;|&apos;/g, "'")
    .replace(/&#(\d+);/g, (_, dec) => String.fromCodePoint(Number(dec)))
    .replace(/&#x([0-9a-fA-F]+);/g, (_, hex) => String.fromCodePoint(parseInt(hex, 16)));
}

/**
 * Parse Spanish-formatted numbers such as "5.789,00", "-1.234,56", or "0,00".
 */
export function parseSpanishNumber(raw: string): number | null {
  if (typeof raw !== 'string') return null;
  let cleaned = decodeHtmlEntities(raw)
    .replace(/\u00a0/g, ' ')
    .replace(/€/g, '')
    .replace(/\s+/g, '')
    .trim();
  if (!cleaned) return null;

  let normalized: string;
  if (cleaned.includes(',')) {
    if (!/^[+-]?(?:\d{1,3}(?:\.\d{3})*|\d+),\d+$/.test(cleaned)) {
      return null;
    }
    normalized = cleaned.replace(/\./g, '').replace(',', '.');
  } else if (/^[+-]?\d{1,3}(?:\.\d{3})+$/.test(cleaned)) {
    normalized = cleaned.replace(/\./g, '');
  } else if (/^[+-]?\d+(?:\.\d+)?$/.test(cleaned)) {
    normalized = cleaned;
  } else {
    return null;
  }

  const num = Number(normalized);
  return Number.isFinite(num) ? num : null;
}

/**
 * Format a numeric value in Spanish decimal notation without thousands separators (e.g. "35000,00").
 */
export function formatSpanishNumber(value: number | string): string {
  if (typeof value === 'string') {
    const trimmed = value.trim();
    if (trimmed.includes(',')) return trimmed;
    const parsed = Number(trimmed);
    if (Number.isFinite(parsed)) {
      return parsed.toFixed(2).replace('.', ',');
    }
    return trimmed;
  }
  return value.toFixed(2).replace('.', ',');
}

export function inputChangeData(value: string, rawDate = false): Record<string, string | number> {
  return rawDate
    ? { value, rawValue: value, start: value.length }
    : { value, start: value.length };
}

export function padCasillaCode(code: string): string {
  const digits = code.replace(/[\[\]\s]/g, '');
  if (/^\d{1,4}$/.test(digits)) {
    return digits.padStart(4, '0');
  }
  return digits;
}

export const RENTA_TRABAJO_POPUPS: Record<string, string> = {
  '0003': 'botonTPDIN',
  '0013': 'botonTPGSS',
  '0014': 'botonTPSIN',
  '0015': 'botonTPCP',
  '0016': 'botonTPGDJ',
};

/** Find the navigation popup button attached to a numbered Renta WEB casilla. */
export function findCasillaPopupButton(widgets: ZkWidget[], code: string): ZkWidget | undefined {
  const padded = padCasillaCode(code);
  const widgetByUuid = new Map<string, ZkWidget>();
  walkWidgets(widgets, (widget) => widgetByUuid.set(widget.uuid, widget));
  const casillaLabel = findWidgets(
    widgets,
    (widget) => widget.props.id === 'idcasilla' && padCasillaCode(String(widget.props.value ?? '')) === padded,
  )[0];
  if (casillaLabel) {
    let parentUuid = casillaLabel.parentUuid;
    while (parentUuid) {
      const parent = widgetByUuid.get(parentUuid);
      if (!parent) break;
      const inputs = findWidgets(
        [parent],
        (widget) =>
          (widget.type === 'zul.inp.Textbox' || widget.type === 'zul.inp.Decimalbox' || widget.type === 'zul.inp.Intbox') &&
          typeof widget.props.id === 'string' && /^[A-Z][A-Z0-9]+$/.test(widget.props.id),
      );
      for (const input of inputs) {
        const pairedButton = findWidgets(
          [parent],
          (widget) => widget.type === 'zul.wgt.Button' && widget.props.id === `boton${String(input.props.id)}`,
        )[0];
        if (pairedButton) return pairedButton;
      }
      parentUuid = parent.parentUuid;
    }
  }

  const casillaPattern = new RegExp(`(?:^|\\D)${padded}(?:\\D|$)`);
  return findWidgets(
    widgets,
    (widget) => {
      if (widget.type !== 'zul.wgt.Button') return false;
      const metadata = [widget.props.id, widget.props.label, widget.props.tooltiptext, widget.props.title]
        .filter((value): value is string => typeof value === 'string')
        .join(' ');
      return casillaPattern.test(metadata);
    },
  )[0];
}

export interface ParsedDatosResumen {
  resumen: Record<string, number>;
  casillas: Record<string, number>;
}

const RESUMEN_CASILLA_LABELS: Array<[RegExp, string]> = [
  [/^base liquidable general sometida a gravamen\b/, '0505'],
  [/^minimo personal y familiar\. parte estatal\b/, '0519'],
  [/^minimo personal y familiar\. parte autonomica\b/, '0520'],
  [/^cuota integra estatal\b/, '0545'],
  [/^cuota integra autonomica\b/, '0546'],
  [/^cuota liquida estatal incrementada(?:\s+total)?\b/, '0570'],
  [/^cuota liquida autonomica incrementada(?:\s+total)?\b/, '0571'],
  [/^cuota resultante de la autoliquidacion\b/, '0595'],
  [/^retenciones y demas pagos a cuenta\b/, '0609'],
];

function normalizedResumenLabel(label: string): string {
  return label.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/\s+/g, ' ').trim();
}

function stripHtmlCell(html: string): string {
  return decodeHtmlEntities(html.replace(/<[^>]+>/g, ' '))
    .replace(/\u00a0/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

/**
 * Parse the HTML table inside AEAT Renta WEB Open's `datosResumen` (`zul.wgt.Html`) widget.
 */
export function parseDatosResumenHtml(html: string): ParsedDatosResumen {
  const resumen: Record<string, number> = {};
  const casillas: Record<string, number> = {};
  if (!html || typeof html !== 'string') {
    return { resumen, casillas };
  }

  const rowRegex = /<tr\b[^>]*>([\s\S]*?)<\/tr>/gi;
  let rowMatch: RegExpExecArray | null;
  while ((rowMatch = rowRegex.exec(html)) !== null) {
    const rowHtml = rowMatch[1];
    const cellRegex = /<t[dh]\b[^>]*>([\s\S]*?)<\/t[dh]>/gi;
    const cells: string[] = [];
    let cellMatch: RegExpExecArray | null;
    while ((cellMatch = cellRegex.exec(rowHtml)) !== null) {
      cells.push(stripHtmlCell(cellMatch[1]));
    }
    if (cells.length === 0) continue;

    // Locate the numeric amount cell (prefer cells with Spanish comma decimals).
    let amountIdx = -1;
    let amount: number | null = null;
    for (let i = 0; i < cells.length; i++) {
      const cell = cells[i];
      if (!cell) continue;
      if (/^[+-]?(?:\d{1,3}(?:\.\d{3})*|\d+),\d+(?:\s*€)?$/.test(cell)) {
        const parsed = parseSpanishNumber(cell);
        if (parsed !== null) {
          amountIdx = i;
          amount = parsed;
          break;
        }
      }
    }

    // Fallback: accept a non-casilla standalone number if no comma-decimal cell exists.
    if (amount === null) {
      for (let i = cells.length - 1; i >= 0; i--) {
        const cell = cells[i];
        if (!cell || /^\[?\d{4}\]?$/.test(cell)) continue;
        const parsed = parseSpanishNumber(cell);
        if (parsed !== null) {
          amountIdx = i;
          amount = parsed;
          break;
        }
      }
    }

    if (amount === null) continue;

    // Extract any 4-digit casilla codes from bracketed "[0505]" or standalone "0505" cells.
    const rowCasillas = new Set<string>();
    for (let i = 0; i < cells.length; i++) {
      if (i === amountIdx) continue;
      const cell = cells[i];
      for (const m of cell.matchAll(/\[(\d{4})\]/g)) {
        rowCasillas.add(m[1]);
      }
      if (/^\d{4}$/.test(cell)) {
        rowCasillas.add(cell);
      }
    }

    // Choose concept label (first non-empty, non-casilla cell before the amount cell).
    let label = '';
    for (let i = 0; i < cells.length; i++) {
      if (i === amountIdx) continue;
      const cell = cells[i];
      if (!cell || /^\[?\d{4}\]?$/.test(cell)) continue;
      label = cell;
      break;
    }

    if (label) {
      resumen[label] = amount;
    }
    for (const code of rowCasillas) {
      casillas[code] = amount;
    }
    if (label) {
      const normalizedLabel = normalizedResumenLabel(label);
      const mappedCode = RESUMEN_CASILLA_LABELS.find(([pattern]) => pattern.test(normalizedLabel))?.[1];
      if (mappedCode) casillas[mappedCode] = amount;
    }
  }

  return { resumen, casillas };
}

export function findDatosResumenHtml(widgets: ZkWidget[]): string | null {
  const byId = findWidgets(widgets, (w) => w.props.id === 'datosResumen')[0];
  if (byId && typeof byId.props.content === 'string') {
    return byId.props.content;
  }
  const htmlWidget = findWidgets(
    widgets,
    (w) =>
      w.type === 'zul.wgt.Html' &&
      typeof w.props.content === 'string' &&
      /<tr\b/i.test(w.props.content),
  )[0];
  return htmlWidget && typeof htmlWidget.props.content === 'string' ? htmlWidget.props.content : null;
}

// ---------------------------------------------------------------------------
// Recursive-descent parser for ZK `zkmx(...)` JS literal trees
// ---------------------------------------------------------------------------

class JsLiteralParser {
  private readonly src: string;
  private pos: number;

  constructor(src: string, start = 0) {
    this.src = src;
    this.pos = start;
  }

  private skipWs(): void {
    const len = this.src.length;
    while (this.pos < len) {
      const ch = this.src.charCodeAt(this.pos);
      if (ch === 32 || ch === 9 || ch === 10 || ch === 13 || ch === 12) {
        this.pos++;
        continue;
      }
      if (ch === 47 && this.pos + 1 < len) {
        const next = this.src.charCodeAt(this.pos + 1);
        if (next === 47) {
          this.pos += 2;
          while (this.pos < len && this.src.charCodeAt(this.pos) !== 10) this.pos++;
          continue;
        }
        if (next === 42) {
          this.pos += 2;
          const end = this.src.indexOf('*/', this.pos);
          this.pos = end === -1 ? len : end + 2;
          continue;
        }
      }
      break;
    }
  }

  private parseString(quote: string): string {
    this.pos++; // skip opening quote
    let out = '';
    const len = this.src.length;
    while (this.pos < len) {
      const ch = this.src[this.pos++];
      if (ch === quote) return out;
      if (ch === '\\' && this.pos < len) {
        const esc = this.src[this.pos++];
        switch (esc) {
          case 'n': out += '\n'; break;
          case 'r': out += '\r'; break;
          case 't': out += '\t'; break;
          case 'b': out += '\b'; break;
          case 'f': out += '\f'; break;
          case 'v': out += '\v'; break;
          case '0': out += '\0'; break;
          case '\\': out += '\\'; break;
          case "'": out += "'"; break;
          case '"': out += '"'; break;
          case '/': out += '/'; break;
          case '\n': break;
          case '\r':
            if (this.src[this.pos] === '\n') this.pos++;
            break;
          case 'x': {
            const hex = this.src.slice(this.pos, this.pos + 2);
            if (/^[0-9a-fA-F]{2}$/.test(hex)) {
              out += String.fromCharCode(parseInt(hex, 16));
              this.pos += 2;
            } else {
              out += 'x';
            }
            break;
          }
          case 'u': {
            const hex = this.src.slice(this.pos, this.pos + 4);
            if (/^[0-9a-fA-F]{4}$/.test(hex)) {
              out += String.fromCharCode(parseInt(hex, 16));
              this.pos += 4;
            } else {
              out += 'u';
            }
            break;
          }
          default:
            out += esc;
        }
      } else {
        out += ch;
      }
    }
    throw new ZkError('PARSE_ERROR', 'Unterminated string in zkmx payload');
  }

  private parseNumber(): number {
    const start = this.pos;
    if (this.src[this.pos] === '-') this.pos++;
    while (this.pos < this.src.length && /[0-9]/.test(this.src[this.pos])) this.pos++;
    if (this.src[this.pos] === '.') {
      this.pos++;
      while (this.pos < this.src.length && /[0-9]/.test(this.src[this.pos])) this.pos++;
    }
    if (this.src[this.pos] === 'e' || this.src[this.pos] === 'E') {
      this.pos++;
      if (this.src[this.pos] === '+' || this.src[this.pos] === '-') this.pos++;
      while (this.pos < this.src.length && /[0-9]/.test(this.src[this.pos])) this.pos++;
    }
    return Number(this.src.slice(start, this.pos));
  }

  private skipBalanced(open: string, close: string): void {
    let depth = 1;
    this.pos++; // skip open
    const len = this.src.length;
    while (this.pos < len && depth > 0) {
      const ch = this.src[this.pos];
      if (ch === "'" || ch === '"') {
        this.parseString(ch);
        continue;
      }
      if (ch === '/' && this.pos + 1 < len && this.src[this.pos + 1] === '/') {
        this.pos += 2;
        while (this.pos < len && this.src[this.pos] !== '\n') this.pos++;
        continue;
      }
      if (ch === '/' && this.pos + 1 < len && this.src[this.pos + 1] === '*') {
        this.pos += 2;
        const end = this.src.indexOf('*/', this.pos);
        this.pos = end === -1 ? len : end + 2;
        continue;
      }
      if (ch === open) depth++;
      else if (ch === close) depth--;
      this.pos++;
    }
  }

  private parseIdentifier(): string {
    const start = this.pos;
    while (this.pos < this.src.length && /[A-Za-z0-9_$]/.test(this.src[this.pos])) {
      this.pos++;
    }
    return this.src.slice(start, this.pos);
  }

  private parseArray(): unknown[] {
    this.pos++; // skip '['
    const arr: unknown[] = [];
    this.skipWs();
    while (this.pos < this.src.length && this.src[this.pos] !== ']') {
      arr.push(this.parseValue());
      this.skipWs();
      if (this.src[this.pos] === ',') {
        this.pos++;
        this.skipWs();
      } else {
        break;
      }
    }
    if (this.src[this.pos] === ']') this.pos++;
    return arr;
  }

  private parseObject(): Record<string, unknown> {
    this.pos++; // skip '{'
    const obj: Record<string, unknown> = {};
    this.skipWs();
    while (this.pos < this.src.length && this.src[this.pos] !== '}') {
      let key: string;
      const ch = this.src[this.pos];
      if (ch === "'" || ch === '"') {
        key = this.parseString(ch);
      } else {
        key = this.parseIdentifier();
      }
      this.skipWs();
      if (this.src[this.pos] === ':') {
        this.pos++;
      } else {
        throw new ZkError('PARSE_ERROR', `Expected ':' after key '${key}' at offset ${this.pos}`);
      }
      obj[key] = this.parseValue();
      this.skipWs();
      if (this.src[this.pos] === ',') {
        this.pos++;
        this.skipWs();
      } else {
        break;
      }
    }
    if (this.src[this.pos] === '}') this.pos++;
    return obj;
  }

  private skipExpressionUntilDelimiter(): string {
    const start = this.pos;
    let paren = 0;
    let bracket = 0;
    let brace = 0;
    const len = this.src.length;
    while (this.pos < len) {
      const ch = this.src[this.pos];
      if (ch === "'" || ch === '"') {
        this.parseString(ch);
        continue;
      }
      if (ch === '(') { paren++; this.pos++; continue; }
      if (ch === ')') {
        if (paren === 0) break;
        paren--; this.pos++; continue;
      }
      if (ch === '[') { bracket++; this.pos++; continue; }
      if (ch === ']') {
        if (bracket === 0) break;
        bracket--; this.pos++; continue;
      }
      if (ch === '{') { brace++; this.pos++; continue; }
      if (ch === '}') {
        if (brace === 0) break;
        brace--; this.pos++; continue;
      }
      if ((ch === ',' || ch === ';') && paren === 0 && bracket === 0 && brace === 0) {
        break;
      }
      this.pos++;
    }
    return this.src.slice(start, this.pos).trim();
  }

  parseValue(): unknown {
    this.skipWs();
    if (this.pos >= this.src.length) {
      throw new ZkError('PARSE_ERROR', 'Unexpected end of zkmx payload');
    }
    const ch = this.src[this.pos];
    if (ch === '[') return this.parseArray();
    if (ch === '{') return this.parseObject();
    if (ch === "'" || ch === '"') return this.parseString(ch);
    if (ch === '-' || (ch >= '0' && ch <= '9')) return this.parseNumber();

    if (/[A-Za-z_$]/.test(ch)) {
      const saved = this.pos;
      const ident = this.parseIdentifier();
      this.skipWs();
      const next = this.src[this.pos];

      if (ident === 'function') {
        if (next === '(') this.skipBalanced('(', ')');
        this.skipWs();
        if (this.src[this.pos] === '{') this.skipBalanced('{', '}');
        return '[Function]';
      }

      if (next === ',' || next === '}' || next === ']' || next === ')' || next === undefined) {
        if (ident === 'true') return true;
        if (ident === 'false') return false;
        if (ident === 'null') return null;
        if (ident === 'undefined') return undefined;
      }

      // Fallback for JS expressions such as zk('w39Pb').detachChildren() or `new Date(...)`
      this.pos = saved;
      return this.skipExpressionUntilDelimiter();
    }

    throw new ZkError('PARSE_ERROR', `Unexpected character '${ch}' at offset ${this.pos}`);
  }
}

// ---------------------------------------------------------------------------
// ZK widget tuple conversion
// ---------------------------------------------------------------------------

function parseWidgetTuple(node: unknown, parentUuid?: string): ZkWidget | null {
  if (!Array.isArray(node) || node.length < 3) return null;
  const rawType = node[0];
  const rawUuid = node[1];
  const rawProps = node[2];
  const rawChildren = node[4];
  const rawMold = node[5];

  const type = rawType === 0 ? 'zk.Desktop' : typeof rawType === 'string' ? rawType : String(rawType);
  const uuid = typeof rawUuid === 'string' ? rawUuid : String(rawUuid);
  const props = rawProps && typeof rawProps === 'object' && !Array.isArray(rawProps)
    ? { ...(rawProps as Record<string, unknown>) }
    : {};

  const widget: ZkWidget = {
    type,
    uuid,
    props,
    children: [],
    ...(parentUuid ? { parentUuid } : {}),
    ...(typeof rawMold === 'string' ? { mold: rawMold } : {}),
  };

  if (Array.isArray(rawChildren)) {
    for (const child of rawChildren) {
      const parsedChild = parseWidgetTuple(child, uuid);
      if (parsedChild) widget.children.push(parsedChild);
    }
  }

  return widget;
}

// ---------------------------------------------------------------------------
// Public HTML parser & widget helpers
// ---------------------------------------------------------------------------

export function parseZkHtml(html: string): ParsedZkPage {
  const titleMatch = html.match(/<title[^>]*>([\s\S]*?)<\/title>/i);
  const title = titleMatch ? decodeHtmlEntities(titleMatch[1].trim()) : '';

  const zkmxIdx = html.indexOf('zkmx(');
  if (zkmxIdx === -1) {
    throw new ZkError('PARSE_ERROR', 'Could not find zkmx(...) bootstrap call in HTML');
  }

  const parser = new JsLiteralParser(html, zkmxIdx + 5);
  const rootRaw = parser.parseValue();
  const rootWidget = parseWidgetTuple(rootRaw);

  const widgets: ZkWidget[] = rootWidget ? [rootWidget] : [];
  const rootProps = rootWidget?.props ?? {};

  const dtid =
    typeof rootProps.dt === 'string'
      ? rootProps.dt
      : html.match(/dt:'([^']+)'/)?.[1]?.replace(/\\x2D/gi, '-') ?? null;

  const zkauPath =
    typeof rootProps.uu === 'string'
      ? rootProps.uu
      : typeof rootProps.rsu === 'string'
        ? rootProps.rsu
        : html.match(/uu:'([^']+)'/)?.[1]?.replace(/\\x2F/gi, '/').replace(/\\x2D/gi, '-') ?? null;

  const contextPath = typeof rootProps.cu === 'string' ? rootProps.cu : null;
  const requestPath = typeof rootProps.ru === 'string' ? rootProps.ru : null;
  const rootUuid = rootWidget?.uuid ?? null;

  return {
    title,
    dtid,
    zkauPath,
    contextPath,
    requestPath,
    rootUuid,
    widgets,
  };
}

export function walkWidgets(widgets: ZkWidget[], visitor: (widget: ZkWidget) => void): void {
  for (const widget of widgets) {
    visitor(widget);
    if (widget.children.length > 0) {
      walkWidgets(widget.children, visitor);
    }
  }
}

export function findWidgets(
  widgets: ZkWidget[],
  predicate: (widget: ZkWidget) => boolean,
): ZkWidget[] {
  const result: ZkWidget[] = [];
  walkWidgets(widgets, (w) => {
    if (predicate(w)) result.push(w);
  });
  return result;
}

export function extractTextNodes(widgets: ZkWidget[]): ZkTextNode[] {
  const nodes: ZkTextNode[] = [];
  walkWidgets(widgets, (w) => {
    const id = typeof w.props.id === 'string' ? w.props.id : undefined;
    for (const attr of ['label', 'value', 'tooltiptext'] as const) {
      const val = w.props[attr];
      if (typeof val === 'string') {
        const trimmed = val.trim();
        if (trimmed.length > 0 && trimmed !== '[Function]') {
          nodes.push({ uuid: w.uuid, ...(id ? { id } : {}), type: w.type, attr, text: trimmed });
        }
      }
    }
  });
  return nodes;
}

export function summarizeWidgets(widgets: ZkWidget[]): ZkWidgetSummary {
  const byType: Record<string, number> = {};
  const buttons: ZkWidgetSummary['buttons'] = [];
  const inputs: ZkWidgetSummary['inputs'] = [];
  const radios: ZkWidgetSummary['radios'] = [];
  const checkboxes: ZkWidgetSummary['checkboxes'] = [];
  const uploads: ZkWidgetSummary['uploads'] = [];
  const keyLabels: ZkWidgetSummary['key_labels'] = [];
  const seenLabels = new Set<string>();
  let total = 0;

  walkWidgets(widgets, (w) => {
    total++;
    byType[w.type] = (byType[w.type] ?? 0) + 1;
    const id = typeof w.props.id === 'string' ? w.props.id : undefined;
    const label = typeof w.props.label === 'string' ? w.props.label.trim() : undefined;
    const tooltiptext = typeof w.props.tooltiptext === 'string' ? w.props.tooltiptext.trim() : undefined;
    const upload = typeof w.props.upload === 'string' ? w.props.upload : undefined;

    if (w.type === 'zul.wgt.Button') {
      buttons.push({
        uuid: w.uuid,
        ...(id ? { id } : {}),
        ...(label ? { label } : {}),
        ...(tooltiptext ? { tooltiptext } : {}),
        ...(upload ? { upload } : {}),
      });
    }

    if (upload || w.type === 'zul.wgt.Fileupload') {
      uploads.push({
        uuid: w.uuid,
        ...(id ? { id } : {}),
        ...(label ? { label } : {}),
        ...(upload ? { upload } : {}),
      });
    }

    if (
      w.type === 'zul.inp.Textbox' ||
      w.type === 'zul.inp.Combobox' ||
      w.type === 'zul.inp.Intbox' ||
      w.type === 'zul.inp.Decimalbox' ||
      w.type === 'zul.db.Datebox'
    ) {
      inputs.push({
        uuid: w.uuid,
        ...(id ? { id } : {}),
        type: w.type,
        ...(w.props.value !== undefined ? { value: w.props.value } : {}),
        ...(tooltiptext ? { tooltiptext } : {}),
        ...(w.props.maxlength !== undefined ? { maxlength: w.props.maxlength } : {}),
      });
    }

    if (w.type === 'zul.wgt.Radio') {
      radios.push({
        uuid: w.uuid,
        ...(id ? { id } : {}),
        ...(label ? { label } : {}),
        ...(typeof w.props.checked === 'boolean' ? { checked: w.props.checked } : {}),
      });
    }

    if (w.type === 'zul.wgt.Checkbox') {
      checkboxes.push({
        uuid: w.uuid,
        ...(id ? { id } : {}),
        ...(tooltiptext ? { tooltiptext } : {}),
        ...(typeof w.props.checked === 'boolean' ? { checked: w.props.checked } : {}),
      });
    }

    if (w.type === 'zul.wgt.Label' && typeof w.props.value === 'string') {
      const text = w.props.value.trim();
      if (
        text.length >= 2 &&
        text.length <= 120 &&
        w.props.visible !== false &&
        !seenLabels.has(text)
      ) {
        seenLabels.add(text);
        keyLabels.push({ uuid: w.uuid, ...(id ? { id } : {}), text });
      }
    }
  });

  return {
    total,
    by_type: byType,
    buttons,
    inputs,
    radios,
    checkboxes,
    uploads,
    key_labels: keyLabels,
  };
}

/**
 * Extract casilla-like label/value pairs from a ZK widget tree.
 */
export function extractCasillas(widgets: ZkWidget[]): Record<string, string | number | boolean> {
  const casillas: Record<string, string | number | boolean> = {};
  walkWidgets(widgets, (w) => {
    const id = typeof w.props.id === 'string' ? w.props.id : '';
    if (!id) return;
    const isCasillaId = /^(cas|CAS|c\d|C\d|DF_|DP_)/.test(id) || /casilla/i.test(id);
    if (!isCasillaId) return;
    if (
      w.type === 'zul.inp.Textbox' ||
      w.type === 'zul.inp.Intbox' ||
      w.type === 'zul.inp.Decimalbox' ||
      w.type === 'zul.inp.Combobox' ||
      w.type === 'zul.wgt.Label'
    ) {
      const val = w.props.value;
      if (typeof val === 'string' || typeof val === 'number' || typeof val === 'boolean') {
        if (val !== '') casillas[id] = val;
      }
    } else if (w.type === 'zul.wgt.Checkbox' || w.type === 'zul.wgt.Radio') {
      if (typeof w.props.checked === 'boolean') {
        casillas[id] = w.props.checked;
      }
    }
  });
  return casillas;
}

// ---------------------------------------------------------------------------
// Cookie jar (uses Headers.getSetCookie() on Node 26)
// ---------------------------------------------------------------------------

export class CookieJar {
  private readonly cookies = new Map<string, string>();

  updateFromHeaders(headers: Headers): void {
    const setCookies: string[] =
      typeof headers.getSetCookie === 'function'
        ? headers.getSetCookie()
        : headers.get('set-cookie')
          ? [headers.get('set-cookie') as string]
          : [];

    for (const raw of setCookies) {
      const firstPart = raw.split(';', 1)[0]?.trim();
      if (!firstPart) continue;
      const eq = firstPart.indexOf('=');
      if (eq === -1) continue;
      const name = firstPart.slice(0, eq).trim();
      const value = firstPart.slice(eq + 1).trim();
      if (/;\s*max-age\s*=\s*0\b/i.test(raw)) {
        this.cookies.delete(name);
      } else {
        this.cookies.set(name, value);
      }
    }
  }

  header(): string | undefined {
    if (this.cookies.size === 0) return undefined;
    return [...this.cookies.entries()].map(([k, v]) => `${k}=${v}`).join('; ');
  }

  toJSON(): Record<string, string> {
    return Object.fromEntries(this.cookies.entries());
  }
}

// ---------------------------------------------------------------------------
// SHA-256 disk cache helpers
// ---------------------------------------------------------------------------

export function computeCacheKey(payload: unknown): string {
  const sortObjectKeys = (value: unknown): unknown => {
    if (Array.isArray(value)) return value.map(sortObjectKeys);
    if (value !== null && typeof value === 'object') {
      const object = value as Record<string, unknown>;
      return Object.fromEntries(
        Object.keys(object).sort().map((key) => [key, sortObjectKeys(object[key])]),
      );
    }
    return value;
  };
  const canonical = JSON.stringify(sortObjectKeys(payload));
  return createHash('sha256').update(canonical).digest('hex');
}

export function readDiskCache<T>(cacheDir: string, key: string): T | null {
  const filePath = join(cacheDir, `${key}.json`);
  if (!existsSync(filePath)) return null;
  try {
    return JSON.parse(readFileSync(filePath, 'utf8')) as T;
  } catch {
    return null;
  }
}

export function writeDiskCache(cacheDir: string, key: string, value: unknown): string {
  mkdirSync(cacheDir, { recursive: true });
  const filePath = join(cacheDir, `${key}.json`);
  writeFileSync(filePath, JSON.stringify(value, null, 2), 'utf8');
  return filePath;
}

// ---------------------------------------------------------------------------
// ZkSession
// ---------------------------------------------------------------------------

export class ZkSession {
  readonly cookies = new CookieJar();
  readonly widgetMap = new Map<string, ZkWidget>();
  widgets: ZkWidget[] = [];
  dtid: string | null = null;
  zkauPath: string | null = null;
  entryUrl: string | null = null;
  title = '';
  lastRs: ZkAuCommand[] = [];
  readonly requestTrace: ZkRecordedRequest[] = [];

  private readonly minDelayMs: number;
  private readonly cacheDir?: string;
  private readonly fetchImpl: typeof fetch;
  private readonly userAgent: string;
  private readonly timeoutMs: number;
  private lastRequestAt = 0;
  private seqId = 1;

  constructor(options: ZkSessionOptions = {}) {
    this.minDelayMs = options.minDelayMs ?? 2000;
    this.cacheDir = options.cacheDir;
    this.fetchImpl = options.fetchImpl ?? globalThis.fetch;
    this.userAgent = options.userAgent ?? DEFAULT_USER_AGENT;
    this.timeoutMs = options.timeoutMs ?? 30_000;
  }

  private async rateLimit(): Promise<void> {
    if (this.minDelayMs <= 0 || this.lastRequestAt === 0) return;
    const elapsed = Date.now() - this.lastRequestAt;
    const wait = this.minDelayMs - elapsed;
    if (wait > 0) {
      await new Promise((resolve) => setTimeout(resolve, wait));
    }
  }

  private buildHeaders(extra: Record<string, string> = {}): Record<string, string> {
    const headers: Record<string, string> = {
      'User-Agent': this.userAgent,
      'Accept-Language': 'es-ES,es;q=0.9',
      ...extra,
    };
    const cookieHeader = this.cookies.header();
    if (cookieHeader) headers['Cookie'] = cookieHeader;
    if (this.entryUrl) headers['Referer'] = this.entryUrl;
    return headers;
  }

  private checkSafety(status: number, body: string, url: string): void {
    if (status === 429) {
      throw new ZkError('RATE_LIMIT', `HTTP 429 Too Many Requests from ${url}`, status);
    }

    if (
      /\b9003\b/.test(body) &&
      /(error|c[oó]digo|code|acceso|solicitud|denegad)/i.test(body)
    ) {
      throw new ZkError('AEAT_9003', `AEAT error 9003 detected at ${url}`, status);
    }

    if (
      /g-recaptcha|hcaptcha|cf-turnstile|captcha-widget|no soy un robot|verificar que (usted )?es human/i.test(
        body,
      )
    ) {
      throw new ZkError('CAPTCHA', `CAPTCHA challenge detected at ${url}`, status);
    }

    if (/contenido improcedente|solicitud bloqueada|acceso denegado|actividad sospechosa|servicio temporalmente no disponible/i.test(body)) {
      throw new ZkError('STATE_ERROR', `Blocking AEAT response detected at ${url}`, status);
    }

    if (status < 200 || status >= 300) {
      throw new ZkError('HTTP_ERROR', `Unexpected HTTP ${status} from ${url}`, status);
    }
  }

  private indexWidget(widget: ZkWidget, parentUuid?: string): void {
    if (parentUuid) widget.parentUuid = parentUuid;
    this.widgetMap.set(widget.uuid, widget);
    for (const child of widget.children) {
      this.indexWidget(child, widget.uuid);
    }
  }

  private dropSubtreeFromMap(widget: ZkWidget): void {
    this.widgetMap.delete(widget.uuid);
    for (const c of widget.children) this.dropSubtreeFromMap(c);
  }

  private removeWidgetRecursive(uuid: string): void {
    const existing = this.widgetMap.get(uuid);
    if (!existing) return;
    if (existing.parentUuid) {
      const parent = this.widgetMap.get(existing.parentUuid);
      if (parent) {
        parent.children = parent.children.filter((c) => c.uuid !== uuid);
      }
    }
    this.dropSubtreeFromMap(existing);
  }

  private applyRs(rs: ZkAuCommand[]): void {
    this.lastRs = rs;
    for (const entry of rs) {
      if (!Array.isArray(entry) || entry.length < 2) continue;
      const [cmd, args] = entry;
      if (!Array.isArray(args)) continue;

      switch (cmd) {
        case 'setAttr': {
          const [ref, name, value] = args;
          const target = this.resolveTarget(ref);
          if (target && typeof name === 'string') {
            target.props[name] = value;
          }
          break;
        }
        case 'setAttrs': {
          const [ref, attrs] = args;
          const target = this.resolveTarget(ref);
          if (target && attrs && typeof attrs === 'object') {
            const values: Record<string, unknown> = Array.isArray(attrs)
              ? Object.fromEntries(Array.from({ length: Math.floor(attrs.length / 2) }, (_, index) => [attrs[index * 2], attrs[index * 2 + 1]]))
              : attrs as Record<string, unknown>;
            Object.assign(target.props, values);
            if (Array.isArray(values.itemsInvalid_)) {
              for (const child of target.children.filter((widget) => widget.type === 'zul.sel.Listitem')) {
                this.dropSubtreeFromMap(child);
              }
              target.children = target.children.filter((widget) => widget.type !== 'zul.sel.Listitem');
              for (const rawItem of values.itemsInvalid_) {
                const item = this.parseAuWidget(rawItem, target.uuid);
                if (item) {
                  target.children.push(item);
                  this.indexWidget(item, target.uuid);
                }
              }
            }
          }
          break;
        }
        case 'addChd': {
          const [parentRef, ...children] = args;
          const parent = this.resolveTarget(parentRef);
          if (!parent) break;
          for (const rawChild of children) {
            const parsed = this.parseAuWidget(rawChild, parent.uuid);
            if (parsed) {
              parent.children.push(parsed);
              this.indexWidget(parsed, parent.uuid);
            }
          }
          break;
        }
        case 'addBfr':
        case 'addAft': {
          const [siblingRef, ...nodes] = args;
          const sibling = this.resolveTarget(siblingRef);
          if (!sibling || !sibling.parentUuid) break;
          const parent = this.widgetMap.get(sibling.parentUuid);
          if (!parent) break;
          const idx = parent.children.findIndex((c) => c.uuid === sibling.uuid);
          if (idx === -1) break;
          const insertAt = cmd === 'addBfr' ? idx : idx + 1;
          const parsedNodes: ZkWidget[] = [];
          for (const rawNode of nodes) {
            const parsed = this.parseAuWidget(rawNode, parent.uuid);
            if (parsed) {
              parsedNodes.push(parsed);
              this.indexWidget(parsed, parent.uuid);
            }
          }
          parent.children.splice(insertAt, 0, ...parsedNodes);
          break;
        }
        case 'rm': {
          const [ref] = args;
          const uuid = this.resolveUuid(ref);
          if (uuid) this.removeWidgetRecursive(uuid);
          break;
        }
        case 'outer': {
          const [ref, rawReplacement] = args;
          const target = this.resolveTarget(ref);
          if (!target) break;
          const parsed = this.parseAuWidget(rawReplacement, target.parentUuid);
          if (!parsed) break;
          const parentUuid = target.parentUuid;
          if (parentUuid) {
            const parent = this.widgetMap.get(parentUuid);
            if (parent) {
              const idx = parent.children.findIndex((c) => c.uuid === target.uuid);
              if (idx !== -1) parent.children[idx] = parsed;
            }
          } else {
            const idx = this.widgets.findIndex((w) => w.uuid === target.uuid);
            if (idx !== -1) this.widgets[idx] = parsed;
          }
          this.dropSubtreeFromMap(target);
          this.indexWidget(parsed, parentUuid);
          break;
        }
        default:
          // Commands like showBusy, echo, script, redirect, etc. are left in lastRs
          break;
      }
    }
  }

  private resolveUuid(ref: unknown): string | null {
    if (typeof ref === 'string') return ref;
    if (ref && typeof ref === 'object' && '$u' in ref && typeof (ref as { $u: unknown }).$u === 'string') {
      return (ref as { $u: string }).$u;
    }
    return null;
  }

  private resolveTarget(ref: unknown): ZkWidget | undefined {
    const uuid = this.resolveUuid(ref);
    return uuid ? this.widgetMap.get(uuid) : undefined;
  }

  private parseAuWidget(raw: unknown, parentUuid?: string): ZkWidget | null {
    let node: unknown = raw;
    if (typeof node === 'string') {
      const trimmed = node.trim();
      if (!trimmed.startsWith('[')) return null;
      try {
        node = new JsLiteralParser(trimmed).parseValue();
      } catch {
        return null;
      }
    }
    while (Array.isArray(node) && node.length > 0 && Array.isArray(node[0])) {
      node = node[0];
    }
    return parseWidgetTuple(node, parentUuid);
  }

  getZkauUrl(): string {
    if (!this.entryUrl || !this.zkauPath) {
      throw new ZkError('STATE_ERROR', 'Session not opened or missing zkauPath');
    }
    return new URL(this.zkauPath, this.entryUrl).toString();
  }

  async open(url: string): Promise<ParsedZkPage> {
    await this.rateLimit();
    this.lastRequestAt = Date.now();

    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), this.timeoutMs);
    let res: Response;
    let html: string;
    try {
      res = await this.fetchImpl(url, {
        method: 'GET',
        headers: this.buildHeaders({
          Accept: 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        }),
        redirect: 'follow',
        signal: controller.signal,
      });
      this.cookies.updateFromHeaders(res.headers);
      html = await res.text();
      this.requestTrace.push({ method: 'GET', url, status: res.status, response_body: html });
    } catch (err) {
      if (err instanceof ZkError) throw err;
      throw new ZkError('NETWORK_ERROR', `Failed to GET ${url}: ${err instanceof Error ? err.message : String(err)}`);
    } finally {
      clearTimeout(timer);
    }

    this.checkSafety(res.status, html, url);

    const parsed = parseZkHtml(html);
    this.entryUrl = res.url || url;
    this.title = parsed.title;
    this.dtid = parsed.dtid;
    this.zkauPath = parsed.zkauPath;
    this.widgets = parsed.widgets;
    this.widgetMap.clear();
    for (const root of this.widgets) {
      this.indexWidget(root);
    }
    return parsed;
  }

  async sendEvents(
    events: ZkEvent[],
  ): Promise<{ rs: ZkAuCommand[]; widgets: ZkWidget[]; raw: ZkAuResponse }> {
    if (!this.dtid) {
      throw new ZkError('STATE_ERROR', 'Session not opened or missing dtid');
    }

    const zkauUrl = this.getZkauUrl();
    const form = new URLSearchParams();
    form.set('dtid', this.dtid);

    for (let i = 0; i < events.length; i++) {
      const ev = events[i];
      form.set(`cmd_${i}`, ev.cmd);
      form.set(`uuid_${i}`, ev.uuid);
      if (ev.data !== undefined) {
        form.set(`data_${i}`, JSON.stringify(ev.data));
      }
    }

    await this.rateLimit();
    this.lastRequestAt = Date.now();

    const origin = new URL(this.entryUrl!).origin;
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), this.timeoutMs);
    let res: Response;
    let text: string;
    try {
      res = await this.fetchImpl(zkauUrl, {
        method: 'POST',
        headers: this.buildHeaders({
          'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8',
          Accept: 'application/json, text/plain, */*',
          Origin: origin,
          'ZK-SID': String(this.seqId++),
          'X-Requested-With': 'XMLHttpRequest',
        }),
        body: form.toString(),
        signal: controller.signal,
      });
      this.cookies.updateFromHeaders(res.headers);
      text = await res.text();
      this.requestTrace.push({ method: 'POST', url: zkauUrl, request_body: form.toString(), status: res.status, response_body: text });
    } catch (err) {
      if (err instanceof ZkError) throw err;
      throw new ZkError('NETWORK_ERROR', `Failed to POST ${zkauUrl}: ${err instanceof Error ? err.message : String(err)}`);
    } finally {
      clearTimeout(timer);
    }

    this.checkSafety(res.status, text, zkauUrl);

    let json: ZkAuResponse;
    try {
      json = JSON.parse(text) as ZkAuResponse;
    } catch {
      try {
        json = new JsLiteralParser(text).parseValue() as ZkAuResponse;
      } catch {
        throw new ZkError('PARSE_ERROR', `Invalid JSON/JS-literal returned from zkau: ${text.slice(0, 200)}`, res.status);
      }
    }

    const rs = Array.isArray(json.rs) ? json.rs : [];
    this.applyRs(rs);
    return { rs, widgets: this.widgets, raw: json };
  }

  async uploadFile(
    uploadUuid: string,
    filename: string,
    content: Uint8Array | string,
    mimeType = 'application/octet-stream',
  ): Promise<{ rs: ZkAuCommand[]; widgets: ZkWidget[]; uploadResponse: string }> {
    if (!this.dtid) {
      throw new ZkError('STATE_ERROR', 'Session not opened or missing dtid');
    }

    const zkauUrl = this.getZkauUrl();
    const uploadUrl = `${zkauUrl}/upload?uuid=${encodeURIComponent(uploadUuid)}&dtid=${encodeURIComponent(this.dtid)}&sid=0&maxsize=-1`;

    const bytes = typeof content === 'string' ? new TextEncoder().encode(content) : content;
    const formData = new FormData();
    formData.append('file', new Blob([bytes], { type: mimeType }), filename);

    await this.rateLimit();
    this.lastRequestAt = Date.now();

    const origin = new URL(this.entryUrl!).origin;
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), this.timeoutMs);
    let res: Response;
    let uploadResponse: string;
    try {
      res = await this.fetchImpl(uploadUrl, {
        method: 'POST',
        headers: this.buildHeaders({ Origin: origin }),
        body: formData,
        signal: controller.signal,
      });
      this.cookies.updateFromHeaders(res.headers);
      uploadResponse = await res.text();
    } catch (err) {
      if (err instanceof ZkError) throw err;
      throw new ZkError('NETWORK_ERROR', `Upload failed at ${uploadUrl}: ${err instanceof Error ? err.message : String(err)}`);
    } finally {
      clearTimeout(timer);
    }

    this.checkSafety(res.status, uploadResponse, uploadUrl);

    const contentIdMatch = uploadResponse.match(/contentId['"]?\s*[:=]\s*['"]([^'"]+)['"]/i);
    const data: Record<string, unknown> = {
      contentId: contentIdMatch?.[1] ?? '0',
      wid: uploadUuid,
      filename,
    };

    const au = await this.sendEvents([
      { uuid: uploadUuid, cmd: 'onUpload', data },
    ]);

    return {
      rs: au.rs,
      widgets: au.widgets,
      uploadResponse,
    };
  }

  getCached<T>(key: string): T | null {
    if (!this.cacheDir) return null;
    return readDiskCache<T>(this.cacheDir, key);
  }

  setCached(key: string, value: unknown): string | null {
    if (!this.cacheDir) return null;
    return writeDiskCache(this.cacheDir, key, value);
  }
}
