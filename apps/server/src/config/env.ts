import { fileURLToPath } from "node:url";
import dotenv from "dotenv";
import { z } from "zod";

// Kök klasördeki .env (src/config ve dist/config için aynı derinlik).
dotenv.config({ path: fileURLToPath(new URL("../../../../.env", import.meta.url)), quiet: true });

const schema = z.object({
  SERVER_PORT: z.coerce.number().default(4000),
  ML_API_URL: z.url().default("http://127.0.0.1:8000"),
  MONGO_URL: z.string().default("mongodb://127.0.0.1:27017/yapay_zeka_egitimi"),
});

export const env = schema.parse(process.env);
