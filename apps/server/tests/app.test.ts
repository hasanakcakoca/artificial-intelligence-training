import request from "supertest";
import { describe, expect, it, vi } from "vitest";
import { createApp } from "../src/app.js";
import { HttpError } from "../src/lib/httpError.js";

function setup() {
  const ml = {
    get: vi.fn(async () => ({})),
    postJson: vi.fn(async () => ({ label: "kargo" })),
    postFile: vi.fn(async () => ({ label: "çanta" })),
  };
  const history = { save: vi.fn(async () => {}), latest: vi.fn(async () => []) };
  return { ml, history, app: createApp({ ml, history }) };
}

describe("API", () => {
  it("tahmini iletir ve geçmişe kaydeder", async () => {
    const { app, history } = setup();
    const res = await request(app).post("/api/text/classify").send({ text: "kargom nerede" });
    expect(res.body).toEqual({ label: "kargo" });
    expect(history.save).toHaveBeenCalledOnce();
  });

  it("geçersiz girdiyi model servisine göndermez", async () => {
    const { app, ml } = setup();
    const res = await request(app).post("/api/text/classify").send({ text: "  " });
    expect(res.status).toBe(400);
    expect(ml.postJson).not.toHaveBeenCalled();
  });

  it("model servisi hatasını durum koduyla aktarır", async () => {
    const { app, ml } = setup();
    ml.postJson.mockRejectedValueOnce(new HttpError(503, "Model yok"));
    const res = await request(app).post("/api/rag/ask").send({ question: "nedir?" });
    expect(res.status).toBe(503);
    expect(res.body.error).toBe("Model yok");
  });

  it("dosyasız görüntü isteğini reddeder", async () => {
    const { app } = setup();
    expect((await request(app).post("/api/vision/classify")).status).toBe(400);
  });
});
