import { Router } from "express";
import type { Deps } from "../../app.js";

export function historyRoutes({ history }: Deps): Router {
  return Router().get("/", async (_req, res) => {
    res.json(await history.latest(20));
  });
}
