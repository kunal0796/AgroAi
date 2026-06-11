const express = require("express");
const router = express.Router();
const Farmer = require("../models/Farmer");

router.post("/onboard", async (req, res) => {
  try {
    const newFarmer = new Farmer(req.body);
    await newFarmer.save();
    res.status(201).json({ message: "Farmer profile created", farmer: newFarmer });
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

router.get("/", async (req, res) => {
  try {
    const farmers = await Farmer.find();
    res.json(farmers);
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

module.exports = router;
