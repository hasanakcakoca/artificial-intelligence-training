import { Router, type RequestHandler } from "express";
import multer from "multer";
import type { Deps } from "../../app.js";
import { HttpError } from "../../lib/httpError.js";
import type { ModuleName } from "../history/history.repository.js";

const upload = multer({ limits: { fileSize: 5 * 1024 * 1024, files: 1 } });

export function visionRoutes({ ml, history }: Deps): Router {
  const forward =
    (path: string, module: ModuleName): RequestHandler =>
    async (req, res) => {
      if (!req.file) throw new HttpError(400, "'file' alanında bir resim gönderin");
      const output = await ml.postFile(path, req.file);
      await history.save(module, { file: req.file.originalname }, output);
      res.json(output);
    };

  return Router()
    .post("/classify", upload.single("file"), forward("/vision/classify", "vision"))
    .post("/invoice", upload.single("file"), forward("/vision/invoice", "invoice"));
}
