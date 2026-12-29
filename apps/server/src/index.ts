import mongoose from "mongoose";
import { createApp } from "./app.js";
import { env } from "./config/env.js";
import { createMlClient } from "./lib/mlClient.js";
import { mongoHistory } from "./modules/history/history.repository.js";

await mongoose.connect(env.MONGO_URL, { serverSelectionTimeoutMS: 5000 });

const app = createApp({ ml: createMlClient(env.ML_API_URL), history: mongoHistory });
// Kimlik doğrulama olmadığı için yalnızca bu bilgisayardan erişilir.
app.listen(env.SERVER_PORT, "127.0.0.1", () => {
  console.log(`API hazır: http://127.0.0.1:${env.SERVER_PORT}`);
});
