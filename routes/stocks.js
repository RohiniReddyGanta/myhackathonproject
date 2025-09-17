import express from "express";
import Stock from "../models/Stock.js";

const router = express.Router();

// Create Stock
router.post("/", async (req, res) => {
  try {
    const stock = new Stock(req.body);
    await stock.save();
    res.status(201).json(stock);
  } catch (err) {
    res.status(400).json({ error: err.message });
  }
});

// Get All Stocks
router.get("/", async (req, res) => {
  const stocks = await Stock.find();
  res.json(stocks);
});

// Update Stock
router.put("/:id", async (req, res) => {
  try {
    const stock = await Stock.findByIdAndUpdate(req.params.id, req.body, { new: true });
    res.json(stock);
  } catch (err) {
    res.status(400).json({ error: err.message });
  }
});

// Delete Stock
router.delete("/:id", async (req, res) => {
  try {
    await Stock.findByIdAndDelete(req.params.id);
    res.json({ message: "Stock deleted" });
  } catch (err) {
    res.status(400).json({ error: err.message });
  }
});

export default router;
