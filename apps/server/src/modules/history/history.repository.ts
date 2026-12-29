import { Prediction } from "./history.model.js";

export type ModuleName = "text" | "sales" | "vision" | "invoice" | "rag";

export interface HistoryRepository {
  save(module: ModuleName, input: unknown, output: unknown): Promise<void>;
  latest(limit: number): Promise<unknown[]>;
}

export const mongoHistory: HistoryRepository = {
  async save(module, input, output) {
    await Prediction.create({ module, input, output });
  },
  latest: (limit) => Prediction.find().sort({ createdAt: -1 }).limit(limit).lean(),
};
