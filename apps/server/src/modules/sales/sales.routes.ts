import { Router } from "express";
import { z } from "zod";
import type { Deps } from "../../app.js";

const forecast = z.object({
  days: z.coerce.number().int().min(1).max(90).default(14),
  campaignDays: z.array(z.number().int().min(1).max(90)).default([]),
});

export function salesRoutes({ ml, history }: Deps): Router {
  return Router()
    .post("/forecast", async (req, res) => {
      const input = forecast.parse(req.body);
      const output = await ml.postJson("/sales/forecast", {
        days: input.days,
        campaign_days: input.campaignDays,
      });
      await history.save("sales", input, output);
      res.json(output);
    })
    .get("/anomalies", async (_req, res) => {
      res.json(await ml.get("/sales/anomalies"));
    });
}
