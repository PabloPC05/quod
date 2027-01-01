/**
 * Cliente HTTP puro para ZK Framework (AEAT Sociedades WEB Open 2025).
 * Sin dependencias externas, sin Playwright/Chromium. Compatible con Node 26 ESM TS.
 */
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

export interface ZkWidget {
  type: string;
  uuid: string;
  props: Record<string, unknown>;
  children: ZkWidget[];
  mold?: string;
}

export interface ParsedZkPage {
  title: string;
  dtid: string;
  zkauPath: string;
  contextPath: string;
  requestPath: string;
  rootUuid: string;
  widgets: ZkWidget[];
  auCommands: Array<{ cmd: string; raw: unknown }>;
}

export interface ZkEventInput {
  uuid: string;
  cmd: string;
  data?: Record<string, unknown>;
}

export interface ZkAuResponse {
  rs: Array<[string, unknown[]]>;
  rid?: number;
}

export type ZkErrorCode =
  | 'HTTP_429'
  | 'AEAT_9003'
  | 'CAPTCHA'
  | 'HTTP_ERROR'
  | 'PARSE_ERROR'
  | 'SESSION_NOT_OPEN'
  | 'INVALID_RESPONSE';

export class ZkError extends Error {
  code: ZkErrorCode;
  status?: number;
  url?: string;
  snippet?: string;

  constructor(
    code: ZkErrorCode,
    message: string,
    opts?: { status?: number; url?: string; snippet?: string },
  ) {
    super(message);
    this.name = 'ZkError';
    this.code = code;
    this.status = opts?.status;
    this.url = opts?.url;
    this.snippet = opts?.snippet;
  }
}

// ---------------------------------------------------------------------------
// Cookie jar mínimo (RFC 6265)
// ---------------------------------------------------------------------------

export class CookieJar {
  private readonly store = new Map<string, string>();

  updateFromHeaders(headers: Headers): void {
    const setCookies: string[] =
      typeof headers.getSetCookie === 'function'
        ? headers.getSetCookie()
        : (() => {
            const raw = headers.get('set-cookie');
            return raw ? [raw] : [];
          })();

    for (const header of setCookies) {
      const firstPart = header.split(';', 1)[0]?.trim();
      if (!firstPart) continue;
      const eq = firstPart.indexOf('=');
      if (eq <= 0) continue;
      const name = firstPart.slice(0, eq).trim();
      const value = firstPart.slice(eq + 1).trim();
      if (name) {
        this.store.set(name, value);
      }
    }
  }

  toHeader(): string {
    const pairs: string[] = [];
    for (const [k, v] of this.store.entries()) {
      pairs.push(`${k}=${v}`);
    }
    return pairs.join('; ');
  }

  entries(): Record<string, string> {
    return Object.fromEntries(this.store.entries());
  }

  get size(): number {
    return this.store.size;
  }
}

// ---------------------------------------------------------------------------
// Parser recursivo seguro para literales JS de ZK (zkmx(...)) — sin eval()
// ---------------------------------------------------------------------------

class JsLiteralParser {
  private readonly src: string;
  private pos = 0;

  constructor(src: string) {
    this.src = src;
  }

  parse(): unknown {
    this.skipWhitespace();
    return this.parseValue();
  }

  private skipWhitespace(): void {
    while (this.pos < this.src.length) {
      const ch = this.src[this.pos];
      if (ch === ' ' || ch === '\t' || ch === '\n' || ch === '\r') {
        this.pos++;
      } else if (ch === '/' && this.src[this.pos + 1] === '/') {
        this.pos += 2;
        while (this.pos < this.src.length && this.src[this.pos] !== '\n') {
          this.pos++;
        }
      } else if (ch === '/' && this.src[this.pos + 1] === '*') {
        this.pos += 2;
        while (
          this.pos + 1 < this.src.length &&
          !(this.src[this.pos] === '*' && this.src[this.pos + 1] === '/')
        ) {
          this.pos++;
        }
        this.pos += 2;
      } else {
        break;
      }
    }
  }

  private parseValue(): unknown {
    this.skipWhitespace();
    if (this.pos >= this.src.length) {
      throw new Error(`Unexpected end of ZK literal at pos ${this.pos}`);
    }
    const ch = this.src[this.pos];

    if (ch === '[') return this.parseArray();
    if (ch === '{') return this.parseObject();
    if (ch === "'" || ch === '"') return this.parseString(ch);
    if (ch === '-' || (ch >= '0' && ch <= '9')) return this.parseNumber();

    // Palabras clave / function / expresiones de llamada (p.ej. zk('id').detachChildren())
    if (this.isIdentStart(ch)) {
      const ident = this.parseIdentifier();
      if (ident === 'true') return true;
      if (ident === 'false') return false;
      if (ident === 'null') return null;
      if (ident === 'undefined') return undefined;
      if (ident === 'function') return this.skipFunction();
      return this.skipExpression(ident);
    }

    throw new Error(`Unexpected character '${ch}' at pos ${this.pos} in ZK literal`);
  }

  private parseArray(): unknown[] {
    this.pos++; // '['
    const out: unknown[] = [];
    this.skipWhitespace();
    if (this.src[this.pos] === ']') {
      this.pos++;
      return out;
    }
    while (this.pos < this.src.length) {
      this.skipWhitespace();
      if (this.src[this.pos] === ']') {
        this.pos++;
        return out;
      }
      if (this.src[this.pos] === ',') {
        out.push(undefined);
        this.pos++;
        continue;
      }
      out.push(this.parseValue());
      this.skipWhitespace();
      if (this.src[this.pos] === ',') {
        this.pos++;
      } else if (this.src[this.pos] === ']') {
        this.pos++;
        return out;
      } else {
        throw new Error(`Expected ',' or ']' at pos ${this.pos}`);
      }
    }
    throw new Error('Unterminated array in ZK literal');
  }

  private parseObject(): Record<string, unknown> {
    this.pos++; // '{'
    const out: Record<string, unknown> = {};
    this.skipWhitespace();
    if (this.src[this.pos] === '}') {
      this.pos++;
      return out;
    }
    while (this.pos < this.src.length) {
      this.skipWhitespace();
      if (this.src[this.pos] === '}') {
        this.pos++;
        return out;
      }
      let key: string;
      const ch = this.src[this.pos];
      if (ch === "'" || ch === '"') {
        key = this.parseString(ch);
      } else if (this.isIdentStart(ch)) {
        key = this.parseIdentifier();
      } else if (ch >= '0' && ch <= '9') {
        key = String(this.parseNumber());
      } else {
        throw new Error(`Expected object key at pos ${this.pos}, got '${ch}'`);
      }
      this.skipWhitespace();
      if (this.src[this.pos] !== ':') {
        throw new Error(`Expected ':' after key '${key}' at pos ${this.pos}`);
      }
      this.pos++;
      out[key] = this.parseValue();
      this.skipWhitespace();
      if (this.src[this.pos] === ',') {
        this.pos++;
      } else if (this.src[this.pos] === '}') {
        this.pos++;
        return out;
      } else {
        throw new Error(`Expected ',' or '}' at pos ${this.pos}`);
      }
    }
    throw new Error('Unterminated object in ZK literal');
  }

  private parseString(quote: string): string {
    this.pos++; // quote
    let out = '';
    while (this.pos < this.src.length) {
      const ch = this.src[this.pos++];
      if (ch === quote) return out;
      if (ch === '\\') {
        const esc = this.src[this.pos++];
        switch (esc) {
          case 'n':
            out += '\n';
            break;
          case 'r':
            out += '\r';
            break;
          case 't':
            out += '\t';
            break;
          case 'b':
            out += '\b';
            break;
          case 'f':
            out += '\f';
            break;
          case 'v':
            out += '\v';
            break;
          case '0':
            out += '\0';
            break;
          case '\\':
          case "'":
          case '"':
          case '/':
            out += esc;
            break;
          case 'x': {
            const hex = this.src.slice(this.pos, this.pos + 2);
            this.pos += 2;
            out += String.fromCharCode(Number.parseInt(hex, 16));
            break;
          }
          case 'u': {
            const hex = this.src.slice(this.pos, this.pos + 4);
            this.pos += 4;
            out += String.fromCharCode(Number.parseInt(hex, 16));
            break;
          }
          case '\n':
            break;
          case '\r':
            if (this.src[this.pos] === '\n') this.pos++;
            break;
          default:
            out += esc;
            break;
        }
      } else {
        out += ch;
      }
    }
    throw new Error('Unterminated string in ZK literal');
  }

  private parseNumber(): number {
    const start = this.pos;
    if (this.src[this.pos] === '-') this.pos++;
    while (this.pos < this.src.length && this.src[this.pos] >= '0' && this.src[this.pos] <= '9') {
      this.pos++;
    }
    if (this.src[this.pos] === '.') {
      this.pos++;
      while (this.pos < this.src.length && this.src[this.pos] >= '0' && this.src[this.pos] <= '9') {
        this.pos++;
      }
    }
    if (this.src[this.pos] === 'e' || this.src[this.pos] === 'E') {
      this.pos++;
      if (this.src[this.pos] === '+' || this.src[this.pos] === '-') this.pos++;
      while (this.pos < this.src.length && this.src[this.pos] >= '0' && this.src[this.pos] <= '9') {
        this.pos++;
      }
    }
    return Number(this.src.slice(start, this.pos));
  }

  private isIdentStart(ch: string): boolean {
    return (
      (ch >= 'a' && ch <= 'z') ||
      (ch >= 'A' && ch <= 'Z') ||
      ch === '_' ||
      ch === '$'
    );
  }

  private isIdentPart(ch: string): boolean {
    return this.isIdentStart(ch) || (ch >= '0' && ch <= '9');
  }

  private parseIdentifier(): string {
    const start = this.pos;
    while (this.pos < this.src.length && this.isIdentPart(this.src[this.pos])) {
      this.pos++;
    }
    return this.src.slice(start, this.pos);
  }

  private skipBalanced(open: string, close: string): void {
    let depth = 0;
    while (this.pos < this.src.length) {
      const ch = this.src[this.pos];
      if (ch === "'" || ch === '"') {
        this.parseString(ch);
        continue;
      }
      if (ch === '/' && this.src[this.pos + 1] === '/') {
        this.pos += 2;
        while (this.pos < this.src.length && this.src[this.pos] !== '\n') this.pos++;
        continue;
      }
      if (ch === '/' && this.src[this.pos + 1] === '*') {
        this.pos += 2;
        while (
          this.pos + 1 < this.src.length &&
          !(this.src[this.pos] === '*' && this.src[this.pos + 1] === '/')
        ) {
          this.pos++;
        }
        this.pos += 2;
        continue;
      }
      if (ch === open) depth++;
      else if (ch === close) {
        depth--;
        this.pos++;
        if (depth === 0) return;
        continue;
      }
      this.pos++;
    }
    throw new Error(`Unbalanced ${open}${close} in ZK literal`);
  }

  private skipFunction(): string {
    this.skipWhitespace();
    if (this.isIdentStart(this.src[this.pos] ?? '')) {
      this.parseIdentifier();
      this.skipWhitespace();
    }
    if (this.src[this.pos] === '(') {
      this.skipBalanced('(', ')');
      this.skipWhitespace();
    }
    if (this.src[this.pos] === '{') {
      this.skipBalanced('{', '}');
    }
    return '[function]';
  }

  private skipExpression(initial: string): string {
    let expr = initial;
    while (this.pos < this.src.length) {
      this.skipWhitespace();
      const ch = this.src[this.pos];
      if (ch === '(') {
        const start = this.pos;
        this.skipBalanced('(', ')');
        expr += this.src.slice(start, this.pos);
      } else if (ch === '.') {
        this.pos++;
        this.skipWhitespace();
        const part = this.parseIdentifier();
        expr += `.${part}`;
      } else {
        break;
      }
    }
    return `[expr:${expr}]`;
  }
}

function extractCallArgSlice(html: string, marker: string): string | null {
  const idx = html.indexOf(marker);
  if (idx === -1) return null;
  let pos = idx + marker.length;
  let depth = 1;
  while (pos < html.length && depth > 0) {
    const ch = html[pos];
    if (ch === "'" || ch === '"') {
      const q = ch;
      pos++;
      while (pos < html.length) {
        const c = html[pos++];
        if (c === '\\') {
          pos++;
        } else if (c === q) {
          break;
        }
      }
      continue;
    }
    if (ch === '/' && html[pos + 1] === '/') {
      pos += 2;
      while (pos < html.length && html[pos] !== '\n') pos++;
      continue;
    }
    if (ch === '/' && html[pos + 1] === '*') {
      pos += 2;
      while (pos + 1 < html.length && !(html[pos] === '*' && html[pos + 1] === '/')) {
        pos++;
      }
      pos += 2;
      continue;
    }
    if (ch === '(') depth++;
    else if (ch === ')') {
      depth--;
      if (depth === 0) return html.slice(idx + marker.length, pos);
    }
    pos++;
  }
  return null;
}

function normalizeWidgetTuple(tuple: unknown): ZkWidget | null {
  if (!Array.isArray(tuple) || tuple.length < 2) return null;
  const type = typeof tuple[0] === 'string' ? tuple[0] : String(tuple[0]);
  const uuid = typeof tuple[1] === 'string' ? tuple[1] : String(tuple[1]);
  const rawProps =
    tuple[2] && typeof tuple[2] === 'object' && !Array.isArray(tuple[2])
      ? (tuple[2] as Record<string, unknown>)
      : {};
  const rawChildren = Array.isArray(tuple[4]) ? tuple[4] : [];
  const children: ZkWidget[] = [];
  for (const child of rawChildren) {
    const w = normalizeWidgetTuple(child);
    if (w) children.push(w);
  }
  const widget: ZkWidget = {
    type,
    uuid,
    props: { ...rawProps },
    children,
  };
  if (typeof tuple[5] === 'string') {
    widget.mold = tuple[5];
  }
  return widget;
}

function decodeHtmlEntities(s: string): string {
  return s
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'");
}

/**
 * Parsea el HTML inicial devuelto por ZK (AEAT Sociedades WEB Open 2025).
 */
export function parseZkHtml(html: string): ParsedZkPage {
  const titleMatch = html.match(/<title[^>]*>([\s\S]*?)<\/title>/i);
  const title = titleMatch ? decodeHtmlEntities(titleMatch[1].trim()) : '';

  const argSlice = extractCallArgSlice(html, 'zkmx(');
  if (!argSlice) {
    throw new ZkError('PARSE_ERROR', 'No se encontró llamada zkmx(...) en el HTML', {
      snippet: html.slice(0, 240),
    });
  }

  let args: unknown[];
  try {
    const parsed = new JsLiteralParser(`[${argSlice}]`).parse();
    if (!Array.isArray(parsed) || parsed.length < 1) {
      throw new Error('zkmx arguments did not parse as array');
    }
    args = parsed;
  } catch (err) {
    throw new ZkError(
      'PARSE_ERROR',
      `Error parseando zkmx(...): ${err instanceof Error ? err.message : String(err)}`,
      { snippet: argSlice.slice(0, 240) },
    );
  }

  const rootTuple = args[0];
  if (!Array.isArray(rootTuple) || rootTuple.length < 3) {
    throw new ZkError('PARSE_ERROR', 'Estructura raíz de zkmx inválida');
  }

  const rootUuid = typeof rootTuple[1] === 'string' ? rootTuple[1] : '';
  const desktopCfg =
    rootTuple[2] && typeof rootTuple[2] === 'object' && !Array.isArray(rootTuple[2])
      ? (rootTuple[2] as Record<string, unknown>)
      : {};

  const dtid = typeof desktopCfg.dt === 'string' ? desktopCfg.dt : '';
  const zkauPath =
    typeof desktopCfg.uu === 'string'
      ? desktopCfg.uu
      : typeof desktopCfg.rsu === 'string'
        ? desktopCfg.rsu
        : '';
  const contextPath = typeof desktopCfg.cu === 'string' ? desktopCfg.cu : '';
  const requestPath = typeof desktopCfg.ru === 'string' ? desktopCfg.ru : '';

  if (!dtid) {
    throw new ZkError('PARSE_ERROR', 'No se encontró dtid (dt) en la cabecera de zkmx');
  }
  if (!zkauPath) {
    throw new ZkError('PARSE_ERROR', 'No se encontró ruta zkau (uu) en la cabecera de zkmx');
  }

  const rawWidgets = Array.isArray(rootTuple[4]) ? rootTuple[4] : [];
  const widgets: ZkWidget[] = [];
  for (const raw of rawWidgets) {
    const w = normalizeWidgetTuple(raw);
    if (w) widgets.push(w);
  }

  const auCommands: Array<{ cmd: string; raw: unknown }> = [];
  const rawAuList = args[2];
  if (Array.isArray(rawAuList)) {
    for (let i = 0; i + 1 < rawAuList.length; i += 2) {
      if (typeof rawAuList[i] === 'string') {
        auCommands.push({ cmd: rawAuList[i] as string, raw: rawAuList[i + 1] });
      }
    }
  }

  return {
    title,
    dtid,
    zkauPath,
    contextPath,
    requestPath,
    rootUuid,
    widgets,
    auCommands,
  };
}

// ---------------------------------------------------------------------------
// Helpers de búsqueda en el árbol de widgets
// ---------------------------------------------------------------------------

export function findWidgets(
  widgets: ZkWidget[],
  predicate: (w: ZkWidget) => boolean,
): ZkWidget[] {
  const results: ZkWidget[] = [];
  const visit = (list: ZkWidget[]): void => {
    for (const w of list) {
      if (predicate(w)) results.push(w);
      if (w.children.length > 0) visit(w.children);
    }
  };
  visit(widgets);
  return results;
}

export function extractTextNodes(widgets: ZkWidget[]): string[] {
  const texts: string[] = [];
  const visit = (list: ZkWidget[]): void => {
    for (const w of list) {
      for (const key of ['label', 'value', 'title', 'tooltiptext'] as const) {
        const val = w.props[key];
        if (typeof val === 'string') {
          const trimmed = val.trim();
          if (trimmed) texts.push(trimmed);
        }
      }
      if (w.children.length > 0) visit(w.children);
    }
  };
  visit(widgets);
  return texts;
}

// ---------------------------------------------------------------------------
// Utilidades numéricas españolas (AEAT Modelo 200)
// ---------------------------------------------------------------------------

/**
 * Parsea un número en formato español (p.ej. "100.000,00" -> 100000,
 * "-12.345,67" -> -12345.67, "0,00" -> 0). Devuelve null si no es numérico.
 */
export function parseSpanishNumber(raw: string): number | null {
  const trimmed = raw.trim().replace(/\u2212/g, '-');
  if (!trimmed) return null;
  if (!/^[+-]?(?:\d{1,3}(?:\.\d{3})*|\d+)(?:,\d+)?$/.test(trimmed)) {
    return null;
  }
  const normalized = trimmed.replace(/\./g, '').replace(',', '.');
  const num = Number(normalized);
  return Number.isFinite(num) ? num : null;
}

/**
 * Formatea un número al formato decimal español sin separador de miles
 * esperado por onChange en inputs de AEAT (p.ej. 100000 -> "100000,00").
 */
export function formatSpanishNumber(value: number | string): string {
  if (typeof value === 'string') {
    const parsed = parseSpanishNumber(value);
    if (parsed !== null) {
      return parsed.toFixed(2).replace('.', ',');
    }
    return value.trim();
  }
  return value.toFixed(2).replace('.', ',');
}

function unwrapTargetUuid(ref: unknown): string {
  if (typeof ref === 'string') return ref;
  if (ref && typeof ref === 'object') {
    if ('$u' in ref && (ref as { $u: unknown }).$u != null) {
      return String((ref as { $u: unknown }).$u);
    }
    if ('$' in ref && (ref as { $: unknown }).$ != null) {
      return String((ref as { $: unknown }).$);
    }
  }
  return '';
}

// ---------------------------------------------------------------------------
// Detección de bloqueos / errores AEAT (429, 9003, CAPTCHA)
// ---------------------------------------------------------------------------

export function detectBlockError(
  status: number,
  body: string,
  url: string,
): ZkError | null {
  const snippet = body.slice(0, 300).replace(/\s+/g, ' ').trim();
  if (status === 429) {
    return new ZkError('HTTP_429', 'AEAT devolvió HTTP 429 (demasiadas peticiones)', {
      status,
      url,
      snippet,
    });
  }
  if (/error\s*(?:code|c[oó]digo)?\s*[:=-]?\s*9003|\b9003\b.*(?:acceso|bloque|peticion|autom)/i.test(body)) {
    return new ZkError('AEAT_9003', 'AEAT devolvió error 9003 (bloqueo/control de acceso)', {
      status,
      url,
      snippet,
    });
  }
  if (/(recaptcha|hcaptcha|turnstile|g-recaptcha|captcha)/i.test(body)) {
    return new ZkError('CAPTCHA', 'Se detectó un desafío CAPTCHA; se aborta sin intentar resolverlo', {
      status,
      url,
      snippet,
    });
  }
  if (status < 200 || status >= 300) {
    return new ZkError('HTTP_ERROR', `Respuesta HTTP no exitosa: ${status}`, {
      status,
      url,
      snippet,
    });
  }
  return null;
}

// ---------------------------------------------------------------------------
// Caché local SHA-256 en disco
// ---------------------------------------------------------------------------

export function computeCacheKey(parts: Record<string, unknown>): string {
  const hash = createHash('sha256');
  hash.update(JSON.stringify(parts));
  return hash.digest('hex');
}

export function readDiskCache<T>(cacheDir: string | undefined, key: string): T | null {
  if (!cacheDir) return null;
  const filePath = join(cacheDir, `${key}.json`);
  if (!existsSync(filePath)) return null;
  try {
    return JSON.parse(readFileSync(filePath, 'utf8')) as T;
  } catch {
    return null;
  }
}

export function writeDiskCache<T>(cacheDir: string | undefined, key: string, value: T): void {
  if (!cacheDir) return;
  mkdirSync(cacheDir, { recursive: true });
  const filePath = join(cacheDir, `${key}.json`);
  writeFileSync(filePath, JSON.stringify(value, null, 2), 'utf8');
}

// ---------------------------------------------------------------------------
// Sesión ZK pura HTTP
// ---------------------------------------------------------------------------

export interface ZkSessionOptions {
  minDelayMs?: number;
  cacheDir?: string;
  userAgent?: string;
  fetchImpl?: typeof fetch;
}

export class ZkSession {
  readonly cookies = new CookieJar();
  readonly minDelayMs: number;
  readonly cacheDir?: string;
  readonly userAgent: string;
  private readonly fetchImpl: typeof fetch;
  private lastRequestAt = 0;

  origin = '';
  entryUrl = '';
  page: ParsedZkPage | null = null;
  widgets: ZkWidget[] = [];
  private widgetIndex = new Map<string, ZkWidget>();
  private parentIndex = new Map<string, ZkWidget | null>();

  constructor(opts: ZkSessionOptions = {}) {
    this.minDelayMs = opts.minDelayMs ?? 2000;
    this.cacheDir = opts.cacheDir;
    this.userAgent =
      opts.userAgent ??
      'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';
    this.fetchImpl = opts.fetchImpl ?? fetch;
  }

  get dtid(): string {
    return this.page?.dtid ?? '';
  }

  get zkauUrl(): string {
    if (!this.page || !this.origin) return '';
    return new URL(this.page.zkauPath, this.origin).toString();
  }

  private async rateLimit(): Promise<void> {
    if (this.minDelayMs <= 0 || this.lastRequestAt === 0) {
      this.lastRequestAt = Date.now();
      return;
    }
    const elapsed = Date.now() - this.lastRequestAt;
    if (elapsed < this.minDelayMs) {
      await new Promise((resolve) => setTimeout(resolve, this.minDelayMs - elapsed));
    }
    this.lastRequestAt = Date.now();
  }

  private buildHeaders(extra: Record<string, string> = {}): Record<string, string> {
    const headers: Record<string, string> = {
      'User-Agent': this.userAgent,
      'Accept-Language': 'es-ES,es;q=0.9',
      ...extra,
    };
    const cookieHeader = this.cookies.toHeader();
    if (cookieHeader) {
      headers.Cookie = cookieHeader;
    }
    return headers;
  }

  private reindexWidgets(): void {
    this.widgetIndex.clear();
    this.parentIndex.clear();
    const walk = (list: ZkWidget[], parent: ZkWidget | null): void => {
      for (const w of list) {
        this.widgetIndex.set(w.uuid, w);
        this.parentIndex.set(w.uuid, parent);
        if (w.children.length > 0) walk(w.children, w);
      }
    };
    walk(this.widgets, null);
  }

  private parseZkWidgetJson(raw: unknown): ZkWidget | null {
    let node: unknown = raw;
    if (typeof node === 'string') {
      try {
        node = new JsLiteralParser(node).parse();
      } catch {
        return null;
      }
    }
    while (Array.isArray(node) && node.length > 0 && Array.isArray(node[0])) {
      node = node[0];
    }
    return normalizeWidgetTuple(node);
  }

  private applyAuResponse(rs: Array<[string, unknown[]]>): void {
    for (const entry of rs) {
      if (!Array.isArray(entry) || entry.length < 2) continue;
      const [cmd, args] = entry;
      if (!Array.isArray(args)) continue;

      if (cmd === 'setAttr' && args.length >= 3) {
        const uuid = unwrapTargetUuid(args[0]);
        const prop = typeof args[1] === 'string' ? args[1] : '';
        const widget = this.widgetIndex.get(uuid);
        if (widget && prop) {
          widget.props[prop] = args[2];
        }
      } else if (cmd === 'setAttrs' && args.length >= 2) {
        const uuid = unwrapTargetUuid(args[0]);
        const attrs = args[1];
        const widget = this.widgetIndex.get(uuid);
        if (widget && attrs && typeof attrs === 'object' && !Array.isArray(attrs)) {
          Object.assign(widget.props, attrs);
        }
      } else if (cmd === 'addChd' && args.length >= 2) {
        const parentUuid = unwrapTargetUuid(args[0]);
        const parent = this.widgetIndex.get(parentUuid);
        const child = this.parseZkWidgetJson(args[1]);
        if (parent && child) {
          parent.children.push(child);
          this.reindexWidgets();
        }
      } else if (cmd === 'addAft' && args.length >= 2) {
        const anchorUuid = unwrapTargetUuid(args[0]);
        const inserted = this.parseZkWidgetJson(args[1]);
        if (inserted) {
          const parent = this.parentIndex.get(anchorUuid);
          if (parent) {
            const idx = parent.children.findIndex((c) => c.uuid === anchorUuid);
            if (idx >= 0) {
              parent.children.splice(idx + 1, 0, inserted);
            } else {
              parent.children.push(inserted);
            }
            this.reindexWidgets();
          } else if (parent === null) {
            const idx = this.widgets.findIndex((c) => c.uuid === anchorUuid);
            if (idx >= 0) {
              this.widgets.splice(idx + 1, 0, inserted);
            } else {
              this.widgets.push(inserted);
            }
            this.reindexWidgets();
          }
        }
      } else if (cmd === 'addBfr' && args.length >= 2) {
        const anchorUuid = unwrapTargetUuid(args[0]);
        const inserted = this.parseZkWidgetJson(args[1]);
        if (inserted) {
          const parent = this.parentIndex.get(anchorUuid);
          if (parent) {
            const idx = parent.children.findIndex((c) => c.uuid === anchorUuid);
            if (idx >= 0) {
              parent.children.splice(idx, 0, inserted);
            } else {
              parent.children.unshift(inserted);
            }
            this.reindexWidgets();
          } else if (parent === null) {
            const idx = this.widgets.findIndex((c) => c.uuid === anchorUuid);
            if (idx >= 0) {
              this.widgets.splice(idx, 0, inserted);
            } else {
              this.widgets.unshift(inserted);
            }
            this.reindexWidgets();
          }
        }
      } else if (cmd === 'rm' && args.length >= 1) {
        const uuid = unwrapTargetUuid(args[0]);
        const parent = this.parentIndex.get(uuid);
        if (parent) {
          parent.children = parent.children.filter((c) => c.uuid !== uuid);
          this.reindexWidgets();
        } else if (parent === null) {
          this.widgets = this.widgets.filter((c) => c.uuid !== uuid);
          this.reindexWidgets();
        }
      } else if (cmd === 'outer' && args.length >= 2) {
        const uuid = unwrapTargetUuid(args[0]);
        const replacement = this.parseZkWidgetJson(args[1]);
        if (replacement) {
          const parent = this.parentIndex.get(uuid);
          if (parent) {
            const idx = parent.children.findIndex((c) => c.uuid === uuid);
            if (idx >= 0) parent.children[idx] = replacement;
            this.reindexWidgets();
          } else if (parent === null) {
            const idx = this.widgets.findIndex((c) => c.uuid === uuid);
            if (idx >= 0) this.widgets[idx] = replacement;
            this.reindexWidgets();
          }
        }
      }
    }
  }

  async open(url: string): Promise<ParsedZkPage> {
    await this.rateLimit();
    const res = await this.fetchImpl(url, {
      method: 'GET',
      headers: this.buildHeaders({
        Accept: 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
      }),
      redirect: 'follow',
    });
    this.cookies.updateFromHeaders(res.headers);
    const body = await res.text();

    const block = detectBlockError(res.status, body, url);
    if (block) throw block;

    const parsed = parseZkHtml(body);
    this.entryUrl = res.url || url;
    this.origin = new URL(this.entryUrl).origin;
    this.page = parsed;
    this.widgets = parsed.widgets;
    this.reindexWidgets();
    return parsed;
  }

  async sendEvents(
    events: ZkEventInput[],
  ): Promise<{ rs: Array<[string, unknown[]]>; widgets: ZkWidget[]; rid?: number }> {
    if (!this.page) {
      throw new ZkError('SESSION_NOT_OPEN', 'La sesión ZK no está abierta (llama a open() primero)');
    }
    await this.rateLimit();

    const params = new URLSearchParams();
    params.set('dtid', this.page.dtid);
    events.forEach((ev, idx) => {
      params.set(`cmd_${idx}`, ev.cmd);
      params.set(`uuid_${idx}`, ev.uuid);
      if (ev.data !== undefined) {
        params.set(`data_${idx}`, JSON.stringify(ev.data));
      }
    });

    const url = this.zkauUrl;
    const res = await this.fetchImpl(url, {
      method: 'POST',
      headers: this.buildHeaders({
        'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8',
        'ZK-SID': String(Date.now() % 10000),
        Referer: this.entryUrl,
        Accept: '*/*',
      }),
      body: params.toString(),
    });
    this.cookies.updateFromHeaders(res.headers);
    const body = await res.text();

    const block = detectBlockError(res.status, body, url);
    if (block) throw block;

    let json: ZkAuResponse;
    try {
      json = JSON.parse(body) as ZkAuResponse;
    } catch {
      try {
        json = new JsLiteralParser(body).parse() as ZkAuResponse;
      } catch (err) {
        throw new ZkError(
          'INVALID_RESPONSE',
          `Respuesta zkau no es JSON ni literal JS válido: ${err instanceof Error ? err.message : String(err)}`,
          { status: res.status, url, snippet: body.slice(0, 240) },
        );
      }
    }

    const rs = Array.isArray(json.rs) ? json.rs : [];
    this.applyAuResponse(rs);
    return { rs, widgets: this.widgets, rid: json.rid };
  }

  async uploadFile(
    uploadUuid: string,
    filename: string,
    content: Uint8Array | Buffer | string,
    mimeType = 'application/octet-stream',
  ): Promise<{ uploadResponse: string; rs: Array<[string, unknown[]]>; widgets: ZkWidget[] }> {
    if (!this.page) {
      throw new ZkError('SESSION_NOT_OPEN', 'La sesión ZK no está abierta (llama a open() primero)');
    }
    await this.rateLimit();

    const bytes = typeof content === 'string' ? Buffer.from(content, 'utf8') : content;
    const uploadUrl =
      `${this.zkauUrl}/upload?uuid=${encodeURIComponent(uploadUuid)}` +
      `&dtid=${encodeURIComponent(this.page.dtid)}&sid=0&maxsize=-1`;

    const form = new FormData();
    const blob = new Blob([new Uint8Array(bytes)], { type: mimeType });
    form.append('file', blob, filename);

    const res = await this.fetchImpl(uploadUrl, {
      method: 'POST',
      headers: this.buildHeaders({
        Referer: this.entryUrl,
      }),
      body: form,
    });
    this.cookies.updateFromHeaders(res.headers);
    const uploadResponse = await res.text();

    const block = detectBlockError(res.status, uploadResponse, uploadUrl);
    if (block) throw block;

    const notify = await this.sendEvents([
      {
        uuid: uploadUuid,
        cmd: 'updateResult',
        data: { contentId: 'z__ul_0', wid: uploadUuid, sid: '0' },
      },
    ]);

    return { uploadResponse, rs: notify.rs, widgets: notify.widgets };
  }

  getWidgetById(id: string): ZkWidget | undefined {
    return findWidgets(this.widgets, (w) => w.props.id === id)[0];
  }

  getWidgetByUuid(uuid: string): ZkWidget | undefined {
    return this.widgetIndex.get(uuid);
  }

  getParentOf(uuid: string): ZkWidget | null | undefined {
    return this.parentIndex.get(uuid);
  }
}
