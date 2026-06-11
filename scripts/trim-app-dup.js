const fs = require("fs");
const path = require("path");

const appPath = path.join(__dirname, "..", "src", "App.jsx");
const lines = fs.readFileSync(appPath, "utf8").split(/\r?\n/);

const cropIdx = lines.findIndex((l) => l.startsWith("const CROP_AI"));
if (cropIdx === -1) {
  console.error("const CROP_AI not found");
  process.exit(1);
}

const chatIdx = lines.findIndex((l) => l.startsWith("const CHAT_RESP"));
if (chatIdx === -1) {
  console.error("const CHAT_RESP not found");
  process.exit(1);
}

let endChat = -1;
for (let j = chatIdx + 1; j < cropIdx; j++) {
  if (lines[j].trim() === "};") {
    let k = j - 1;
    while (k > chatIdx && lines[k].trim() === "") k--;
    if (k > chatIdx && lines[k].includes("ta:[")) {
      endChat = j;
      break;
    }
  }
}

if (endChat === -1) {
  console.error("Could not find end of CHAT_RESP");
  process.exit(1);
}

const out = [...lines.slice(0, endChat + 1), "", ...lines.slice(cropIdx)].join("\n");
fs.writeFileSync(appPath, out, "utf8");
console.log("Trimmed duplicate block after CHAT_RESP (kept through line", endChat + 1, ")");
