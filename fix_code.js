const fs = require("fs");

// 1. Fix App.jsx Health Logic
let appJsx = fs.readFileSync("src/App.jsx", "utf8");
appJsx = appJsx.replace(
  /const isHealthy = data\.result\.toLowerCase\(\)\.includes\("healthy"\)[^;]+;/g,
  `const resText = (data.result || "").toLowerCase();
      let isHealthy = resText.includes("healthy") || resText.includes("none") || resText.includes("risk ✅");
      if (resText.includes("whitefly") || resText.includes("bollworm") || resText.includes("mosaic") || resText.includes("redrot")) {
        isHealthy = false;
      }
      const isHealthyFinal = isHealthy;`
);

appJsx = appJsx.replace(
  /health: isHealthy \?/g,
  "health: isHealthyFinal ?"
);
appJsx = appJsx.replace(
  /status: isHealthy \?/g,
  "status: isHealthyFinal ?"
);
appJsx = appJsx.replace(
  /color: isHealthy \?/g,
  "color: isHealthyFinal ?"
);
appJsx = appJsx.replace(
  /yield: isHealthy \?/g,
  "yield: isHealthyFinal ?"
);
appJsx = appJsx.replace(
  /irrigation: isHealthy \?/g,
  "irrigation: isHealthyFinal ?"
);
appJsx = appJsx.replace(
  /disease: isHealthy \?/g,
  "disease: isHealthyFinal ?"
);

fs.writeFileSync("src/App.jsx", appJsx, "utf8");
console.log("App.jsx updated!");

// 2. Fix server/index.js DB connection
let serverIdx = fs.readFileSync("server/index.js", "utf8");
serverIdx = serverIdx.replace(
  /mongoose\.connect\(process\.env\.MONGODB_URI\)/g,
  `const dbUri = process.env.MONGODB_URI || "mongodb://127.0.0.1:27017/agroai";
mongoose.connect(dbUri, { useNewUrlParser: true, useUnifiedTopology: true })`
);
fs.writeFileSync("server/index.js", serverIdx, "utf8");
console.log("server/index.js updated!");

// 3. Update Farmer Route to populate dashboard data
let farmerRoute = fs.readFileSync("server/routes/farmer.js", "utf8");
farmerRoute = farmerRoute.replace(
  /res\.status\(201\)\.json\(\{ message: "Farmer profile created", farmer: newFarmer \}\);/,
  `// Create some customized dashboard data based on the farmer's crops and acres
    let baseYield = 60;
    if (newFarmer.primaryCrop === "Wheat") baseYield += 20;
    if (newFarmer.primaryCrop === "Sugarcane") baseYield += 10;
    
    // Generate realistic multi-month data
    const chartData = [
      {m:"Jan",yield:baseYield,moisture:55,health:70},
      {m:"Feb",yield:baseYield-2,moisture:52,health:68},
      {m:"Mar",yield:baseYield+11,moisture:63,health:78},
      {m:"Apr",yield:baseYield+18,moisture:70,health:82},
      {m:"May",yield:baseYield+15,moisture:65,health:77},
      {m:"Jun",yield:baseYield+28,moisture:80,health:91}
    ];

    res.status(201).json({ 
      message: "Farmer profile created", 
      farmer: newFarmer,
      dashboard: { chartData }
    });`
);
fs.writeFileSync("server/routes/farmer.js", farmerRoute, "utf8");
console.log("server/routes/farmer.js updated!");

