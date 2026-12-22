import { spawn } from "node:child_process";
import { mkdtempSync, realpathSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { createInterface } from "node:readline";
import { Transform } from "node:stream";
import { QuodNotReadyError } from "./quod_client.ts";

export interface LunaUsage { tokens_in: number; tokens_out: number }

export const LUNA_MODEL = "gpt-6-luna";
const MAX_PROTOCOL_BYTES = 1024 * 1024;
const MAX_PROMPT_BYTES = 64 * 1024;
const MAX_ANSWER_BYTES = 32 * 1024;
const DISABLED_FEATURES = [
  "apps", "plugins", "remote_plugin", "hooks", "memories", "external_agent_memory_import",
  "shell_tool", "unified_exec", "multi_agent", "multi_agent_v2", "goals",
];
const PASSIVE_NOTIFICATIONS = new Set([
  "remoteControl/status/changed", "account/updated", "account/rateLimits/updated",
  "thread/started", "thread/status/changed", "turn/moderationMetadata",
  "item/agentMessage/delta", "item/reasoning/summaryTextDelta", "item/reasoning/summaryPartAdded",
  "item/reasoning/textDelta",
]);

function object(value: unknown): Record<string, unknown> {
  if (!value || typeof value !== "object" || Array.isArray(value)) {
    throw new QuodNotReadyError("Respuesta inválida del protocolo de Luna");
  }
  return value as Record<string, unknown>;
}

function empty(value: unknown): boolean {
  return Array.isArray(value) && value.length === 0;
}

export class LunaUnitError extends QuodNotReadyError {}
export class LunaTransientError extends LunaUnitError {}
export class LunaTimeoutError extends LunaTransientError {}
export class LunaQuotaError extends LunaUnitError {}

function quota(error: unknown): boolean {
  if (!error || typeof error !== "object") return false;
  const { code, codexErrorInfo } = error as Record<string, unknown>;
  return code === 429 || [code, codexErrorInfo].some(value =>
    value === "usageLimitExceeded" || value === "rateLimitExceeded" || value === "rate_limit_exceeded");
}

export async function requestIsolatedLuna(
  prompt: string,
  { executable = "codex", timeoutMs = 120_000, review, onTurn }: {
    onTurn?: (usage?: LunaUsage) => void;
    executable?: string; timeoutMs?: number; review?: (answer: string) => Promise<string | undefined>;
  } = {},
): Promise<string> {
  if (!prompt.trim() || Buffer.byteLength(prompt) > MAX_PROMPT_BYTES) {
    throw new LunaUnitError("La petición a Luna está vacía o excede el límite");
  }
  const scratch = mkdtempSync(join(realpathSync(tmpdir()), "quod-luna-"));
  const child = spawn(executable, [
    "app-server", "--listen", "stdio://", "--log-dir", join(scratch, "logs"),
    "-c", 'web_search="disabled"', "-c", "analytics.enabled=false",
    ...DISABLED_FEATURES.flatMap((feature) => ["--disable", feature]),
  ], { cwd: scratch, detached: process.platform !== "win32", stdio: ["pipe", "pipe", "pipe"] });
  // Drain diagnostics without persisting provider output or including it in CLI errors.
  child.stderr.resume();
  let unavailable = false;
  const closed = new Promise<void>((resolve) => {
    child.once("close", () => resolve());
    child.on("error", () => {
      unavailable = true;
      if (child.pid === undefined) {
        child.stdout.destroy();
        child.stderr.destroy();
        resolve();
      }
    });
  });
  child.stdin.on("error", () => { unavailable = true; });
  function terminate() {
    // Wrappers can exit while the binary still owns the other end of the pipe.
    if (child.pid !== undefined && process.platform !== "win32") {
      try { process.kill(-child.pid, "SIGKILL"); } catch { child.kill("SIGKILL"); }
    } else if (child.pid !== undefined) child.kill("SIGKILL");
    reader.close();
    child.stdin.destroy();
    child.stdout.destroy();
    child.stderr.destroy();
  }
  let timedOut = false;
  const deadline = () => setTimeout(() => {
    timedOut = true;
    terminate();
  }, timeoutMs);

  let timer = deadline();
  let reviewing = false;
  let previousTurn: string | undefined;
  let protocolBytes = 0;
  let exceeded = false;
  const bounded = new Transform({
    transform(chunk: Buffer, _encoding, callback) {
      protocolBytes += chunk.length;
      if (protocolBytes > MAX_PROTOCOL_BYTES) {
        exceeded = true;
        terminate();
        callback();
        return;
      }
      callback(null, chunk);
    },
  });
  const reader = createInterface({ input: child.stdout.pipe(bounded), crlfDelay: Infinity });
  const send = (message: object) => child.stdin.write(`${JSON.stringify(message)}\n`);
  let expectedReply = 1;
  let threadId: string | undefined;
  let turnId: string | undefined;
  let usage: LunaUsage | undefined;
  let answer: string | undefined;
  let completed = false;

  function recordTurn(id: unknown): void {
    if (typeof id !== "string" || !id || id === previousTurn || (turnId !== undefined && turnId !== id)) {
      throw new QuodNotReadyError("El turno de Luna no coincide con la petición");
    }
    turnId = id;
  }

  try {
    if (child.pid === undefined) {
      await closed;
      throw new QuodNotReadyError("No se pudo iniciar Codex para Luna");
    }
    send({
      id: 1, method: "initialize",
      params: {
        clientInfo: { name: "quod_loop", title: "Quod Loop", version: "0.3.0" },
        capabilities: { experimentalApi: true },
      },
    });

    for await (const line of reader) {
      if (exceeded || timedOut) break;
      const message = object(JSON.parse(line) as unknown);
      if (typeof message.method === "string") {
        if (message.id !== undefined) throw new QuodNotReadyError("Luna solicitó ejecutar una acción externa");
        if (message.method === "thread/tokenUsage/updated") {
          // Solo contadores del turno vigente. El total del hilo incluye el intento anterior.
          const event = message.params as {threadId?: string; turnId?: string;
            tokenUsage?: {last?: {inputTokens?: number; outputTokens?: number}}} | undefined;
          const last = event?.tokenUsage?.last;
          if (turnId && event?.threadId === threadId && event.turnId === turnId && last &&
              typeof last.inputTokens === "number" && Number.isSafeInteger(last.inputTokens) && last.inputTokens >= 0 &&
              typeof last.outputTokens === "number" && Number.isSafeInteger(last.outputTokens) && last.outputTokens >= 0) {
            usage = { tokens_in: last.inputTokens, tokens_out: last.outputTokens };
          }
          continue;
        }
        if (PASSIVE_NOTIFICATIONS.has(message.method)) continue;
        const params = object(message.params);
        if (expectedReply < 5 || params.threadId !== threadId) {
          throw new QuodNotReadyError("Notificación inesperada en la sesión de Luna");
        }
        if (message.method === "turn/started" || message.method === "turn/completed") {
          const turn = object(params.turn);
          recordTurn(turn.id);
          if (message.method === "turn/completed") {
            if (turn.status !== "completed" && quota(turn.error)) throw new LunaQuotaError("Cuota de Luna agotada");
            if (turn.status === "failed") throw new LunaTransientError("Falló el turno de Luna");
            if (turn.status !== "completed") throw new LunaTransientError("Luna no completó el turno");
            completed = true;
          }
        } else if (message.method === "item/started" || message.method === "item/completed") {
          recordTurn(params.turnId);
          const item = object(params.item);
          if (item.type !== "userMessage" && item.type !== "reasoning" && item.type !== "agentMessage") {
            throw new QuodNotReadyError("Luna emitió un elemento distinto de texto o razonamiento");
          }
          if (message.method === "item/completed" && item.type === "agentMessage" &&
              (item.phase === "final_answer" || item.phase == null)) {
            if (answer !== undefined || typeof item.text !== "string" ||
                Buffer.byteLength(item.text) > MAX_ANSWER_BYTES) {
              throw new LunaUnitError("Respuesta de Luna ambigua o demasiado extensa");
            }
            answer = item.text;
          }
        } else {
          if (message.method === "error") {
            // An error may precede the reply to turn/start. Bind any supplied ID to that reply.
            if (params.turnId != null || turnId !== undefined) recordTurn(params.turnId);
            if (quota(params.error)) throw new LunaQuotaError("Cuota de Luna agotada");
            if (params.willRetry === true) continue;
            throw new LunaTransientError("Se interrumpió el turno de Luna");
          }
          const name = /^[a-zA-Z/]{1,80}$/.test(message.method) ? message.method : "desconocido";
          throw new QuodNotReadyError("Evento no permitido en la sesión de Luna: " + name);
        }
      } else {
        if (message.id === expectedReply && quota(message.error)) throw new LunaQuotaError("Cuota de Luna agotada");
        if (message.id === expectedReply && expectedReply >= 5 && message.error &&
            [502, 503, 504].includes(Number(object(message.error).code))) {
          throw new LunaTransientError("Servicio de Luna no disponible");
        }
        if (message.id !== expectedReply || message.error !== undefined) {
          throw new QuodNotReadyError(`Codex rechazó o alteró la negociación de Luna (paso ${expectedReply})`);
        }
        const result = object(message.result);
        switch (expectedReply++) {
          case 1:
            send({ method: "initialized" });
            send({ id: 2, method: "account/read", params: { refreshToken: false } });
            break;
          case 2:
            if (object(result.account).type !== "chatgpt") {
              throw new QuodNotReadyError("Luna requiere una sesión de Codex iniciada con ChatGPT");
            }
            send({
              id: 3, method: "thread/start",
              params: {
                cwd: scratch, model: LUNA_MODEL, modelProvider: "openai", allowProviderModelFallback: false,
                sandbox: "read-only", approvalPolicy: "never", ephemeral: true, isolatedDynamicTools: true,
                dynamicTools: [], environments: [], runtimeWorkspaceRoots: [],
                serviceTier: "default",
                baseInstructions: "Eres un redactor de Catala sin herramientas.",
                developerInstructions: "Devuelve únicamente el texto solicitado.",
              },
            });
            break;
          case 3: {
            const thread = object(result.thread);
            const sandbox = object(result.sandbox);
            if (result.model !== LUNA_MODEL || result.modelProvider !== "openai" ||
                result.approvalPolicy !== "never" || sandbox.type !== "readOnly" || sandbox.networkAccess !== false ||
                result.cwd !== scratch || result.isolatedDynamicTools !== true ||
                (result.serviceTier != null && result.serviceTier !== "default") ||
                !empty(result.runtimeWorkspaceRoots) || !empty(result.instructionSources) ||
                thread.ephemeral !== true || typeof thread.id !== "string" || !thread.id) {
              throw new QuodNotReadyError("Codex no confirmó el aislamiento obligatorio de Luna");
            }
            threadId = thread.id;
            send({ id: 4, method: "mcpServerStatus/list", params: { threadId, detail: "toolsAndAuthOnly", limit: 1 } });
            break;
          }
          case 4:
            if (!empty(result.data) || result.nextCursor != null) {
              throw new QuodNotReadyError("Codex expuso un inventario MCP en la sesión de Luna");
            }
            send({
              id: 5, method: "turn/start",
              params: { threadId, input: [{ type: "text", text: prompt, text_elements: [] }] },
            });
            break;
          case 5:
          case 6:
            recordTurn(object(result.turn).id);
            break;
        }
      }
      if (completed && expectedReply === (previousTurn ? 7 : 6)) {
        if (!answer?.trim()) throw new LunaTransientError("Luna devolvió una respuesta vacía");
        onTurn?.(usage);
        if (!previousTurn && review) {
          clearTimeout(timer);
          reviewing = true;
          const feedback = await review(answer);
          reviewing = false;
          if (!feedback) return answer;
          if (Buffer.byteLength(feedback) > MAX_PROMPT_BYTES || exceeded) {
            throw new LunaUnitError("La reparación excedió el límite del protocolo de Luna");
          }
          if (unavailable || child.exitCode !== null || child.signalCode !== null) {
            throw new LunaTransientError("Codex se cerró durante la revisión del candidato");
          }
          protocolBytes = 0;
          usage = undefined;
          previousTurn = turnId;
          turnId = undefined;
          completed = false;
          answer = undefined;
          timer = deadline();
          send({ id: 6, method: "turn/start",
            params: { threadId, input: [{ type: "text", text: feedback, text_elements: [] }] } });
          continue;
        }
        return answer;
      }
    }

    if (timedOut) throw new LunaTimeoutError("Se agotó el tiempo del intento de Luna");
    if (exceeded) throw new LunaUnitError("El protocolo de Luna excedió el límite de salida");
    if (turnId || previousTurn) throw new LunaTransientError("Se cerró el hilo durante el turno de Luna");
    if (unavailable) throw new QuodNotReadyError("No se pudo iniciar Codex para Luna");
    throw new QuodNotReadyError("Codex se cerró antes de completar el turno de Luna");
  } catch (error) {
    if (reviewing || error instanceof QuodNotReadyError) throw error;
    throw new QuodNotReadyError("Error al procesar el protocolo de Luna");
  } finally {
    clearTimeout(timer);
    terminate();
    if (child.pid !== undefined) {
      let limit: ReturnType<typeof setTimeout> | undefined;
      try { await Promise.race([closed, new Promise<void>(resolve => { limit = setTimeout(resolve, 1500); })]); }
      finally { clearTimeout(limit); child.unref(); }
    }
    rmSync(scratch, { recursive: true, force: true });
  }
}
