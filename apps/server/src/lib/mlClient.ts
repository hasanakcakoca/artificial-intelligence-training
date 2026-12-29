import { HttpError } from "./httpError.js";

export interface MlClient {
  get(path: string): Promise<unknown>;
  postJson(path: string, body: unknown): Promise<unknown>;
  postFile(path: string, file: { buffer: Buffer; originalname: string }): Promise<unknown>;
}

export function createMlClient(baseUrl: string): MlClient {
  async function call(path: string, init?: RequestInit): Promise<unknown> {
    let response: Response;
    try {
      response = await fetch(baseUrl + path, { ...init, signal: AbortSignal.timeout(600_000) });
    } catch {
      throw new HttpError(502, "Model servisine (ml-api) ulaşılamadı");
    }
    const body = (await response.json().catch(() => ({}))) as { detail?: unknown };
    if (!response.ok) {
      const detail = typeof body.detail === "string" ? body.detail : "Model servisi hatası";
      throw new HttpError(response.status, detail);
    }
    return body;
  }

  return {
    get: (path) => call(path),
    postJson: (path, body) =>
      call(path, {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify(body),
      }),
    postFile: (path, file) => {
      const form = new FormData();
      form.append("file", new Blob([new Uint8Array(file.buffer)]), file.originalname);
      return call(path, { method: "POST", body: form });
    },
  };
}
