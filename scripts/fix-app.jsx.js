const fs = require("fs");
const path = require("path");

const appPath = path.join(__dirname, "..", "src", "App.jsx");
let s = fs.readFileSync(appPath, "utf8");
const before = s.length;

s = s.replace(/\0/g, "");
s = s.replace(/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/g, "");

// Restore comment boundary before LANGS (may be merged or corrupted)
s = s.replace(/\/\*\s*DATA\s*const\s+LANGS/g, "/* DATA */\nconst LANGS");

// Placeholder flag if mangled
s = s.replace(/flag:"<\?<\?"/g, 'flag:"\u2728"');

// Remove duplicate tail: second copy of gu/ta entries + }; + const CHAT_RESP
const marker = '\n??!"';
const idx = s.indexOf(marker);
if (idx !== -1) {
  const nextClose = s.indexOf("};\n\nconst CROP_AI", idx);
  if (nextClose !== -1) {
    s = s.slice(0, idx) + s.slice(nextClose);
  }
}

// If still duplicate CHAT_RESP blocks, keep first only
const cr = "\nconst CHAT_RESP = ";
const first = s.indexOf(cr);
const second = s.indexOf(cr, first + 1);
if (second !== -1) {
  const third = s.indexOf("\nconst CROP_AI", second);
  if (third !== -1) {
    s = s.slice(0, second) + s.slice(third);
  }
}

fs.writeFileSync(appPath, s, "utf8");
console.log("chars", before, "->", s.length);
