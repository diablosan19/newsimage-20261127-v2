import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

// The entry is a finished front page drawn by draw.py in this repo.
// This program only copies it to the output directory and checks
// that the bytes it ships are really a PNG.
const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  console.error("MAKEFUN_OUTPUT_DIR is not set");
  process.exit(1);
}
const src = join(import.meta.dirname, "entry.png");
const bytes = readFileSync(src);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = bytes.length > 8 && pngMagic.every((b, i) => bytes[i] === b);
if (!isPng) {
  console.error("entry.png does not start with PNG magic bytes");
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
console.log("wrote entry.png (" + bytes.length + " bytes)");
