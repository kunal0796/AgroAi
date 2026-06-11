const express = require('express');
const mongoose = require('mongoose');
const cors = require('cors');
require('dotenv').config();

const app = express();

app.use(cors());

app.use(express.json());

// Connect to local MongoDB
mongoose.connect(process.env.MONGODB_URI)
  .then(() => console.log("MongoDB connected"))
  .catch(err => {
    console.log("MongoDB not running, continuing without DB");
  });

// Routes

app.use('/api/auth', require('./routes/auth'));
app.use("/api/fields", require("./routes/fields"));
app.use("/api/predict", require("./routes/predict"));
app.use("/api/contact", require("./routes/contact"));
app.use("/api/farmer", require("./routes/farmer"));

const PORT = process.env.PORT || 5000;
app.listen(PORT, () => console.log(`🚀 Server running on http://localhost:${PORT}`));