const mongoose = require("mongoose");
const Field = require("./models/Field");
require("dotenv").config();

const MONGODB_URI = process.env.MONGODB_URI || "mongodb://127.0.0.1:27017/logindb";

const seedData = [
  { fieldName: "Field Alpha", crop: "Wheat", acres: 847, health: 92, moisture: 68, ndvi: 0.82, status: "Healthy" },
  { fieldName: "Field Beta", crop: "Rice", acres: 523, health: 78, moisture: 55, ndvi: 0.67, status: "Monitor" },
  { fieldName: "Field Gamma", crop: "Cotton", acres: 312, health: 96, moisture: 74, ndvi: 0.91, status: "Excellent" },
  { fieldName: "Field Delta", crop: "Maize", acres: 198, health: 61, moisture: 42, ndvi: 0.44, status: "Alert" }
];

async function seed() {
  try {
    await mongoose.connect(MONGODB_URI);
    console.log("Connected to MongoDB");
    
    await Field.deleteMany({});
    console.log("Cleared old fields");
    
    await Field.insertMany(seedData);
    console.log("Inserted mock fields");
    
    process.exit(0);
  } catch (err) {
    console.error(err);
    process.exit(1);
  }
}

seed();
