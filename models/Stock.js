// models/Stock.js
import mongoose from "mongoose";

const stockSchema = new mongoose.Schema({
  name: { type: String, required: true },
  symbol: { type: String, required: true, unique: true },
  price: { type: Number, required: true },
  quantity: { type: Number, required: true },
  updatedAt: { type: Date, default: Date.now }
});

export default mongoose.model("Stock", stockSchema);
