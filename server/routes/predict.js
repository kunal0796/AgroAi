const express = require("express");
const router = express.Router();
const { spawn } = require("child_process");
const path = require("path");
const multer = require("multer");
const fs = require("fs");

// Configure storage for uploads
const storage = multer.diskStorage({
  destination: (req, file, cb) => {
    const uploadDir = path.join(__dirname, "../uploads");
    if (!fs.existsSync(uploadDir)) {
      fs.mkdirSync(uploadDir, { recursive: true });
    }
    cb(null, uploadDir);
  },
  filename: (req, file, cb) => {
    cb(null, Date.now() + "-" + file.originalname);
  }
});

const upload = multer({ storage });

router.post("/", upload.single("image"), (req, res) => {

  console.log("✅ PREDICT API CALLED (Multipart)");

  const { crop } = req.body;
  
  // Use the uploaded file's path, or fallback to sample for backwards compatibility
  const absImagePath = req.file 
    ? req.file.path 
    : path.join(__dirname, "../../ml_models/sample.jpeg");

  console.log("Crop:", crop);
  console.log("Image Path:", absImagePath);

  const scriptPath = path.join(
    __dirname,
    "../../ml_models/test.py"
  );
  
  console.log("Python script:", scriptPath);

  const py = spawn("py", [scriptPath, crop, absImagePath]);

  let result = "";
  let responseSent = false;

  py.on("error", (err) => {
    console.error("❌ FAILED TO SPAWN PYTHON:", err);
    if (!responseSent) {
      responseSent = true;
      res.status(500).json({ success: false, error: "Failed to start AI model process. Make sure 'py' is available." });
    }
  });

  py.stdout.on("data", (data) => {
    const chunk = data.toString();
    console.log("PYTHON [stdout]:", chunk);
    result += chunk;
  });

  py.stderr.on("data", (data) => {
    console.error("PYTHON [stderr]:", data.toString());
  });

  py.on("close", (code) => {
    if (responseSent) return;
    console.log("Python finished with code", code);
    
    if (code !== 0 && !result) {
      responseSent = true;
      return res.status(500).json({ success: false, error: `AI model exited with code ${code}` });
    }

    responseSent = true;
    res.json({ result: result.trim() });
  });

});

module.exports = router;