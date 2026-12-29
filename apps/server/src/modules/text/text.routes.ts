import { Router } from "express";
import { z } from "zod";
import type { Deps } from "../../app.js";

const classify = z.object({
  text: z.string().trim().min(1).max(2000),
  method: z.enum(["tfidf", "embedding"]).default("embedding"),
});

export function textRoutes({ ml, history }: Deps): Router {
  return Router().post("/classify", async (req, res) => {
    const input = classify.parse(req.body);
    const output = await ml.postJson("/text/classify", input);
    await history.save("text", input, output);
    res.json(output);
  });
}
