import { model, Schema } from "mongoose";

const schema = new Schema(
  {
    module: { type: String, required: true, index: true },
    input: { type: Schema.Types.Mixed, required: true },
    output: { type: Schema.Types.Mixed, required: true },
  },
  { timestamps: true },
);

export const Prediction = model("Prediction", schema);
