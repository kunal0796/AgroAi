const fs = require("fs");
const path = require("path");

const appPath = path.join(__dirname, "..", "src", "App.jsx");
const lines2 = fs.readFileSync(appPath, "utf8").split(/\r?\n/);

// Index 3 = line 4 = en entry
const enLine = lines2[3];
if (!enLine || !enLine.includes("en:")) {
  console.error("Expected en: at line 4");
  process.exit(1);
}

const enBody = enLine
  .replace(/^\s*en:\s*/, "")
  .replace(/,\s*$/, "");

function entry(key, label, flag) {
  const inner = enBody.replace(
    /^\{\s*label:"English",\s*flag:"[^"]*",\s*/,
    `{ label:${JSON.stringify(label)}, flag:${JSON.stringify(flag)}, `
  );
  return `  ${key}: ${inner},`;
}

const block = [
  entry("hi", "Hindi", "🇮🇳"),
  entry("mr", "Marathi", "🇮🇳"),
  entry("gu", "Gujarati", "🇮🇳"),
  entry("ta", "Tamil", "🇮🇳"),
];

const out = [...lines2.slice(0, 4), ...block, ...lines2.slice(8)].join("\n");
fs.writeFileSync(appPath, out, "utf8");
console.log("Replaced hi, mr, gu, ta with en-based stubs.");
