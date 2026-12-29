import express from "express";
import type { MlClient } from "./lib/mlClient.js";
import { errorHandler } from "./middleware/errorHandler.js";
import type { HistoryRepository } from "./modules/history/history.repository.js";
import { historyRoutes } from "./modules/history/history.routes.js";
import { ragRoutes } from "./modules/rag/rag.routes.js";
import { salesRoutes } from "./modules/sales/sales.routes.js";
import { textRoutes } from "./modules/text/text.routes.js";
import { visionRoutes } from "./modules/vision/vision.routes.js";

/** Dış bağımlılıklar dışarıdan verilir; testlerde sahteleri kullanılır. */
export interface Deps {
  ml: MlClient;
  history: HistoryRepository;
}

export function createApp(deps: Deps) {
  const app = express();
  app.use(express.json({ limit: "100kb" }));
  app.use("/api/text", textRoutes(deps));
  app.use("/api/sales", salesRoutes(deps));
  app.use("/api/vision", visionRoutes(deps));
  app.use("/api/rag", ragRoutes(deps));
  app.use("/api/history", historyRoutes(deps));
  app.use(errorHandler);
  return app;
}
