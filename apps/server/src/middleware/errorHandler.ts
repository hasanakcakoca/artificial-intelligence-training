import type { ErrorRequestHandler } from "express";
import multer from "multer";
import { z, ZodError } from "zod";
import { HttpError } from "../lib/httpError.js";

export const errorHandler: ErrorRequestHandler = (error, _req, res, _next) => {
  if (error instanceof ZodError) {
    res.status(400).json({ error: z.prettifyError(error) });
  } else if (error instanceof multer.MulterError) {
    res.status(413).json({ error: "Dosya kabul edilmedi (en fazla 5 MB, tek dosya)" });
  } else if (error instanceof HttpError) {
    res.status(error.status).json({ error: error.message });
  } else if (error?.type === "entity.parse.failed") {
    res.status(400).json({ error: "Geçersiz JSON" });
  } else {
    console.error(error);
    res.status(500).json({ error: "Beklenmeyen sunucu hatası" });
  }
};
