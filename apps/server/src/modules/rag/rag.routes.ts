import { Router } from "express";
import { z } from "zod";
import type { Deps } from "../../app.js";

const ask = z.object({ question: z.string().trim().min(1).max(1000) });

export function ragRoutes({ ml, history }: Deps): Router {
  return Router().post("/ask", async (req, res) => {
    const input = ask.parse(req.body);
    const output = await ml.postJson("/rag/ask", input);
    await history.save("rag", input, output);
    res.json(output);
  });
}
